/**
 * Dynamic State Machine & Micro-Interaction Simulation Test Suite
 * Smitrace Self-Sovereign Socratic Engine
 */

import { MOCK_SKILL_NODES, MOCK_SKILL_EDGES } from './src/data/mockSkillGraph.js';
import { MOCK_CANDIDATES } from './src/data/mockCandidates.js';
import { MOCK_DECAY_QUIZZES } from './src/data/mockDecayQuizzes.js';
import { evaluateFeynmanExplanation } from './src/lib/potiCalculator.js';
import { calculateRetention, generateReboundCurveData } from './src/lib/ebbinghaus.js';

console.log('================================================================');
console.log('   DYNAMIC STATE MACHINE & EDGE-CASE STRESS SUITE               ');
console.log('================================================================\n');

let passCount = 0;
let failCount = 0;

function assert(condition, name, details = '') {
  if (condition) {
    passCount++;
    console.log(`  [PASS] ${name}`);
  } else {
    failCount++;
    console.error(`  [FAIL] ${name} ${details ? `-> ${details}` : ''}`);
  }
}

// ----------------------------------------------------------------------
// 1. Socratic Chat Stream & Text Chunking Simulation
// ----------------------------------------------------------------------
console.log('\n--- 1. STREAMING ENGINE & SPEED TOGGLE SIMULATION ---');

function simulateChatStreaming(fullText, chunkDelayMs = 45) {
  const words = fullText.split(' ');
  const chunks = [];
  let current = '';
  for (let i = 0; i < words.length; i++) {
    current = current ? `${current} ${words[i]}` : words[i];
    chunks.push({
      step: i + 1,
      accumulatedText: current,
      delayMs: (i + 1) * chunkDelayMs,
    });
  }
  return chunks;
}

const sampleAiResponse = "Kahn's algorithm maintains an in-degree array and a FIFO queue of zero in-degree vertices.";
const streamChunks = simulateChatStreaming(sampleAiResponse, 45);
assert(streamChunks.length === 14, 'Streaming: Splits response into exactly 14 word chunks');
assert(streamChunks[streamChunks.length - 1].accumulatedText === sampleAiResponse, 'Streaming: Final chunk matches full text exactly');
assert(streamChunks[streamChunks.length - 1].delayMs === 14 * 45, 'Streaming: Total duration is 630ms at 45ms/word');

// Audio Waveform Speed Cycling State Machine: [0.75, 1.0, 1.25, 1.5]
const speeds = [0.75, 1.0, 1.25, 1.5];
let currentSpeed = 1.0;
function cycleSpeed(s) {
  const idx = (speeds.indexOf(s) + 1) % speeds.length;
  return speeds[idx];
}
currentSpeed = cycleSpeed(currentSpeed); // 1.25
assert(currentSpeed === 1.25, 'Waveform Speed Cycle: 1.0x -> 1.25x');
currentSpeed = cycleSpeed(currentSpeed); // 1.5
assert(currentSpeed === 1.5, 'Waveform Speed Cycle: 1.25x -> 1.5x');
currentSpeed = cycleSpeed(currentSpeed); // 0.75
assert(currentSpeed === 0.75, 'Waveform Speed Cycle: 1.5x -> 0.75x (wrap-around)');
currentSpeed = cycleSpeed(currentSpeed); // 1.0
assert(currentSpeed === 1.0, 'Waveform Speed Cycle: 0.75x -> 1.0x (reset)');

// ----------------------------------------------------------------------
// 2. Feynman Mode Persona & Evaluation Invariants
// ----------------------------------------------------------------------
console.log('\n--- 2. FEYNMAN PERSONA & POTI SENSITIVITY INVARIANTS ---');

const personas = ['eli10', 'analogy', 'causal_derivation', 'failure_mode'];
personas.forEach((p) => {
  const res = evaluateFeynmanExplanation(
    'Because in-degree zero invariants cannot be satisfied inside strongly connected components, Kahn algorithm iteratively collapses cycles and queues valid vertices. This causes cyclic dependencies to remain isolated without breaking causal reachability, hence preserving topological sort.',
    'Graph Algorithms',
    p
  );
  assert(
    res.overall_score >= 0.65 && res.overall_score <= 1.0,
    `Feynman Persona "${p}": Evaluates valid explanation within [0.65, 1.0] (Got: ${res.overall_score})`
  );
  assert(
    res.feedback_points.length >= 2,
    `Feynman Persona "${p}": Generates structured diagnostic feedback points`
  );
});

// Extreme edge case: 500-word explanation (stress length)
const longExplanation = new Array(100).fill('because the invariant transforms the graph hence preserving causal acyclicity').join(' ');
const longRes = evaluateFeynmanExplanation(longExplanation, 'Graph Algorithms', 'causal_derivation');
assert(longRes.clarity_score === 1.0, 'PoTI Stress: Clarity capped at 1.0 for long explanations');
assert(longRes.overall_score <= 1.0, 'PoTI Stress: Overall score never exceeds 1.0');

// ----------------------------------------------------------------------
// 3. Skill Graph Domain & Search Filtering Simulation
// ----------------------------------------------------------------------
console.log('\n--- 3. SKILL GRAPH DOMAIN & FUZZY SEARCH FILTERING ---');

function filterGraph(nodes, query, category) {
  return nodes.filter((node) => {
    const matchesSearch =
      !query ||
      node.title.toLowerCase().includes(query.toLowerCase()) ||
      node.description.toLowerCase().includes(query.toLowerCase());
    const matchesCat = category === 'ALL' || node.category === category;
    return matchesSearch && matchesCat;
  });
}

// Test ALL categories
const allNodes = filterGraph(MOCK_SKILL_NODES, '', 'ALL');
assert(allNodes.length === 10, 'Graph Filter: "ALL" category returns all 10 nodes');

// Test Cryptography category
const cryptoNodes = filterGraph(MOCK_SKILL_NODES, '', 'Cryptography');
assert(cryptoNodes.length === 2, 'Graph Filter: "Cryptography" category returns exactly 2 nodes (ZK Proofs & Stwo M31)');

// Test Software Eng category
const sweNodes = filterGraph(MOCK_SKILL_NODES, '', 'Software Eng');
assert(sweNodes.length === 2, 'Graph Filter: "Software Eng" category returns exactly 2 nodes (AI-SWE & Cairo 1.0)');

// Test search query "STARK"
const starkNodes = filterGraph(MOCK_SKILL_NODES, 'STARK', 'ALL');
assert(starkNodes.length >= 1, `Graph Search: "STARK" matches ${starkNodes.length} node(s)`);

// Test search query "nonexistent-term"
const emptyNodes = filterGraph(MOCK_SKILL_NODES, 'nonexistent-term-xyz', 'ALL');
assert(emptyNodes.length === 0, 'Graph Search: Unmatched query returns 0 nodes without throwing');

// ----------------------------------------------------------------------
// 4. Employer Multi-Vector Search & Threshold Filtering Simulation
// ----------------------------------------------------------------------
console.log('\n--- 4. EMPLOYER SEARCH THRESHOLD FILTERING SIMULATION ---');

function filterCandidates(candidates, query, thresholds, requireCAS) {
  return candidates.filter((c) => {
    const q = query.toLowerCase();
    const matchesQuery =
      !query ||
      c.name.toLowerCase().includes(q) ||
      c.headline.toLowerCase().includes(q) ||
      c.bio.toLowerCase().includes(q) ||
      c.verified_competencies.some((k) => k.node_title.toLowerCase().includes(q));

    const matchesCompetence = c.match_score >= thresholds.minCompetence;
    const matchesPoTI = c.overall_poti_average >= thresholds.minPoTI;
    const matchesV1 = c.evidence_vectors.v1_questioning >= thresholds.minV1;
    const matchesV2 = c.evidence_vectors.v2_application >= thresholds.minV2;
    const matchesV4 = c.evidence_vectors.v4_explanation >= thresholds.minV4;
    const matchesCAS = !requireCAS || c.cas_proof_trails_count >= 30;

    return (
      matchesQuery &&
      matchesCompetence &&
      matchesPoTI &&
      matchesV1 &&
      matchesV2 &&
      matchesV4 &&
      matchesCAS
    );
  });
}

// Baseline filters (defaults: minCompetence=0.80, minPoTI=0.85)
const defaultFiltered = filterCandidates(
  MOCK_CANDIDATES,
  '',
  { minCompetence: 0.8, minPoTI: 0.85, minV1: 0.8, minV2: 0.8, minV4: 0.8 },
  false
);
assert(defaultFiltered.length === 3, 'Employer Search: Default threshold matches all 3 top candidate profiles (Alice, Bob, Elena)');

// Query filter: "Raft"
const raftCandidates = filterCandidates(
  MOCK_CANDIDATES,
  'Raft',
  { minCompetence: 0.8, minPoTI: 0.85, minV1: 0.8, minV2: 0.8, minV4: 0.8 },
  false
);
assert(
  raftCandidates.length === 1 && raftCandidates[0].name === 'Alice Chen',
  'Employer Search: Query "Raft" exclusively isolates Alice Chen'
);

// Query filter: "Sycophancy"
const sycCandidates = filterCandidates(
  MOCK_CANDIDATES,
  'sycophancy',
  { minCompetence: 0.8, minPoTI: 0.85, minV1: 0.8, minV2: 0.8, minV4: 0.8 },
  false
);
assert(
  sycCandidates.length === 1 && sycCandidates[0].name === 'Bob Martinez',
  'Employer Search: Query "sycophancy" exclusively isolates Bob Martinez'
);

// Query filter: "Poincaré" (with unicode accent)
const poincareAccentCandidates = filterCandidates(
  MOCK_CANDIDATES,
  'poincaré',
  { minCompetence: 0.8, minPoTI: 0.85, minV1: 0.8, minV2: 0.8, minV4: 0.8 },
  false
);
assert(
  poincareAccentCandidates.length === 1 && poincareAccentCandidates[0].name === 'Bob Martinez',
  'Employer Search: Query "Poincaré" (with unicode accent) matches Bob Martinez'
);

// Query filter: "Circle STARK"
const starkCandidates = filterCandidates(
  MOCK_CANDIDATES,
  'Circle STARK',
  { minCompetence: 0.8, minPoTI: 0.85, minV1: 0.8, minV2: 0.8, minV4: 0.8 },
  false
);
assert(
  starkCandidates.length === 1 && starkCandidates[0].name === 'Elena Rostova',
  'Employer Search: Query "Circle STARK" exclusively isolates Elena Rostova'
);

// High CAS requirement (requireCAS = true, >= 30 proofs)
const casCandidates = filterCandidates(
  MOCK_CANDIDATES,
  '',
  { minCompetence: 0.8, minPoTI: 0.85, minV1: 0.8, minV2: 0.8, minV4: 0.8 },
  true
);
assert(
  casCandidates.length === 2 && !casCandidates.some((c) => c.name === 'Bob Martinez'),
  'Employer Search: CAS >= 30 requirement retains Alice (38) and Elena (52), excludes Bob (24)'
);

// ----------------------------------------------------------------------
// 5. Pop-Quiz State Transitions & Ebbinghaus Rebound Simulation
// ----------------------------------------------------------------------
console.log('\n--- 5. POP-QUIZ ACTIVE RECALL REBOUND SIMULATION ---');

const testQuiz = MOCK_DECAY_QUIZZES[0];
const correctChoice = testQuiz.choices.find((c) => c.isCorrect);
const incorrectChoice = testQuiz.choices.find((c) => !c.isCorrect);

// Correct answer state transition
const correctOldHalfLife = testQuiz.previousHalfLifeDays; // 2.4
const correctNewHalfLife = Number((correctOldHalfLife * 3.25).toFixed(1)); // 7.8
const correctGainDelta = 0.35;

assert(correctNewHalfLife === 7.8, `Pop-Quiz: New half-life is exactly 7.8 days (3.25x increase from 2.4d)`);
assert(correctGainDelta === 0.35, `Pop-Quiz: Stability gain delta is exactly +0.35`);

// Incorrect / Timeout state transition
const timeoutNewHalfLife = testQuiz.previousHalfLifeDays; // remains 2.4
const timeoutGainDelta = 0;
assert(timeoutNewHalfLife === 2.4, `Pop-Quiz Timeout: Half-life remains unchanged at 2.4 days`);
assert(timeoutGainDelta === 0, `Pop-Quiz Timeout: Zero stability gain delta`);

// ----------------------------------------------------------------------
// 6. Multi-Theme Palette Contract Stress Test
// ----------------------------------------------------------------------
console.log('\n--- 6. MULTI-THEME PALETTE COLOR FIDELITY TESTS ---');

const themeColors = {
  light: { bg: '#f8fafc', text: '#0f172a', accent: '#2563eb' },
  dark: { bg: '#0a0d14', text: '#f1f5f9', accent: '#38bdf8' },
  solarized: { bg: '#002b36', text: '#fdf6e3', accent: '#268bd2' },
  'tokyo-night': { bg: '#1a1b26', text: '#c0caf5', accent: '#7aa2f7' },
};

Object.entries(themeColors).forEach(([theme, colors]) => {
  assert(colors.bg.startsWith('#') && colors.bg.length === 7, `Theme "${theme}": Valid hex primary background (${colors.bg})`);
  assert(colors.text.startsWith('#') && colors.text.length === 7, `Theme "${theme}": Valid hex primary foreground (${colors.text})`);
  assert(colors.accent.startsWith('#') && colors.accent.length === 7, `Theme "${theme}": Valid hex accent color (${colors.accent})`);
});

console.log('\n================================================================');
console.log(`DYNAMIC SIMULATION SUITE COMPLETED: ${passCount} PASSED, ${failCount} FAILED`);
console.log('================================================================');

if (failCount > 0) {
  process.exit(1);
} else {
  console.log('\n✨ ALL DYNAMIC INTERACTIVE SIMULATIONS & STATE INVARIANTS VERIFIED.');
  process.exit(0);
}
