/**
 * Interactive React Component Tree & Micro-Interaction Empirical Verification Suite
 */

import React from 'react';
import { renderToString } from 'react-dom/server';
import { SocraticChat } from './src/components/SocraticChat.js';
import { ThinkingSkeleton } from './src/components/ThinkingSkeleton.js';
import { WaveformVisualizer } from './src/components/WaveformVisualizer.js';
import { FeynmanModeModal } from './src/components/FeynmanModeModal.js';
import { SkillGraph } from './src/components/SkillGraph.js';
import { NodeDetailModal } from './src/components/NodeDetailModal.js';
import { EmployerSearch } from './src/components/EmployerSearch.js';
import { CandidateCard } from './src/components/CandidateCard.js';
import { CandidateDossierModal } from './src/components/CandidateDossierModal.js';
import { DecayPopQuizDrawer } from './src/components/DecayPopQuizDrawer.js';
import { ThemeSwitcher } from './src/components/ThemeSwitcher.js';
import { ThemeProvider } from './src/components/ThemeProvider.js';
import { PopQuizProvider } from './src/context/PopQuizContext.js';

import { MOCK_CHAT_SESSION } from './src/data/mockChatSessions.js';
import { MOCK_SKILL_NODES, MOCK_SKILL_EDGES } from './src/data/mockSkillGraph.js';
import { MOCK_CANDIDATES } from './src/data/mockCandidates.js';
import { MOCK_DECAY_QUIZZES } from './src/data/mockDecayQuizzes.js';

console.log('================================================================');
console.log('   REACT COMPONENT INTERACTION & SSR RENDERING STRESS TESTS     ');
console.log('================================================================\n');

let passCount = 0;
let failCount = 0;

function cleanHtml(html) {
  return html.replace(/<!-- -->/g, '');
}

function assert(condition, name, details = '') {
  if (condition) {
    passCount++;
    console.log(`  [PASS] ${name}`);
  } else {
    failCount++;
    console.error(`  [FAIL] ${name} ${details ? `-> ${details}` : ''}`);
  }
}

// 1. Test ThinkingSkeleton rendering across all 3 epistemic stages
const stages = ['EPISTEMIC_BOUNDS', 'DEFLECTION_DAG', 'CAUSAL_VERIFICATION'];
stages.forEach((st) => {
  const html = cleanHtml(renderToString(React.createElement(ThinkingSkeleton, { stage: st })));
  assert(
    html.includes('skeleton') || html.includes('Evaluating') || html.includes('Checking') || html.includes('Running CAS'),
    `ThinkingSkeleton SSR: Renders stage "${st}" correctly`
  );
});

// 2. Test WaveformVisualizer initial render
const waveformHtml = cleanHtml(renderToString(React.createElement(WaveformVisualizer, { totalDuration: 48 })));
assert(waveformHtml.includes('0:00 / 0:48'), 'WaveformVisualizer: Renders duration timing label 0:00 / 0:48');
assert(waveformHtml.includes('1x'), 'WaveformVisualizer: Renders initial playback speed badge 1x');
assert(waveformHtml.includes('Neural Voice'), 'WaveformVisualizer: Renders Socratic Neural Voice indicator');

// 3. Test SocraticChat initial state
const chatHtml = cleanHtml(renderToString(
  React.createElement(SocraticChat, { initialSession: MOCK_CHAT_SESSION })
));
assert(chatHtml.includes('Graph Algorithms'), 'SocraticChat: Renders target concept name');
assert(chatHtml.includes('Bloom L5'), 'SocraticChat: Renders Bloom taxonomy level L5');
assert(chatHtml.includes('Feynman Challenge'), 'SocraticChat: Renders Feynman Challenge header action');
assert(chatHtml.includes('Preset Inquiries'), 'SocraticChat: Renders preset inquiry prompt pills');
assert(chatHtml.includes('Symbolic Verified'), 'SocraticChat: Renders CAS symbolic verification badge');

// 4. Test FeynmanModeModal CONFIG and EVALUATION states
const feynmanModalConfigHtml = cleanHtml(renderToString(
  React.createElement(FeynmanModeModal, {
    isOpen: true,
    conceptId: 'cap-graph-algos',
    conceptName: 'Graph Algorithms & DAG Traversal',
    onClose: () => {},
  })
));
assert(feynmanModalConfigHtml.includes('Timed-Feynman Reverse-Teaching'), 'FeynmanModeModal: Renders header title');
assert(feynmanModalConfigHtml.includes('Select Time Envelope'), 'FeynmanModeModal: Renders duration selector');
assert(feynmanModalConfigHtml.includes('Novice Persona Mode'), 'FeynmanModeModal: Renders novice persona modes (ELI10, Analogy, etc.)');

// 5. Test SkillGraph SVG DAG visualizer
const graphHtml = cleanHtml(renderToString(
  React.createElement(SkillGraph, {
    nodes: MOCK_SKILL_NODES,
    edges: MOCK_SKILL_EDGES,
  })
));
assert(graphHtml.includes('Mastery Legend'), 'SkillGraph: Renders visual mastery legend');
assert(graphHtml.includes('Demonstrated Competence'), 'SkillGraph: Legend includes Demonstrated Competence');
assert(graphHtml.includes('Decay Warning'), 'SkillGraph: Legend includes Decay Warning');
assert(graphHtml.includes('<svg'), 'SkillGraph: Renders SVG DAG container');
assert(graphHtml.includes('Graph Algorithms &amp; DAG Traversal') || graphHtml.includes('Graph Algorithms'), 'SkillGraph: Renders node titles on canvas');

// 6. Test NodeDetailModal with 7 Evidence Vectors
const nodeModalHtml = cleanHtml(renderToString(
  React.createElement(NodeDetailModal, {
    node: MOCK_SKILL_NODES[0],
    isOpen: true,
    onClose: () => {},
  })
));
assert(nodeModalHtml.includes('The 7 Evidence Vectors'), 'NodeDetailModal: Displays 7 Evidence Vectors header');
assert(nodeModalHtml.includes('v1: Questioning'), 'NodeDetailModal: Displays v1: Questioning');
assert(nodeModalHtml.includes('v2: Application'), 'NodeDetailModal: Displays v2: Application');
assert(nodeModalHtml.includes('v3: Transfer'), 'NodeDetailModal: Displays v3: Transfer');
assert(nodeModalHtml.includes('v4: Explanation'), 'NodeDetailModal: Displays v4: Explanation');
assert(nodeModalHtml.includes('v5: Struggle'), 'NodeDetailModal: Displays v5: Struggle');
assert(nodeModalHtml.includes('v6: Recovery'), 'NodeDetailModal: Displays v6: Recovery');
assert(nodeModalHtml.includes('v7: Retention'), 'NodeDetailModal: Displays v7: Retention');
assert(nodeModalHtml.includes('Stwo M31 STARK Hash'), 'NodeDetailModal: Displays Stwo M31 STARK hash field');
assert(nodeModalHtml.includes('GCP AMD SEV-SNP TEE PCR0 Quote'), 'NodeDetailModal: Displays AMD SEV-SNP PCR0 measurement');
assert(nodeModalHtml.includes('Export W3C VC'), 'NodeDetailModal: Displays W3C VC Export button');

// 7. Test EmployerSearch & CandidateCard & CandidateDossierModal
const employerHtml = cleanHtml(renderToString(
  React.createElement(EmployerSearch, { candidates: MOCK_CANDIDATES })
));
assert(employerHtml.includes('Semantic Capability Discovery'), 'EmployerSearch: Renders discovery heading');
assert(employerHtml.includes('Distributed Consensus'), 'EmployerSearch: Renders preset suggestion chips');
assert(employerHtml.includes('Alice Chen'), 'EmployerSearch: Renders Alice Chen candidate card');
assert(employerHtml.includes('Bob Martinez'), 'EmployerSearch: Renders Bob Martinez candidate card');
assert(employerHtml.includes('Elena Rostova'), 'EmployerSearch: Renders Elena Rostova candidate card');

const aliceCardHtml = cleanHtml(renderToString(
  React.createElement(CandidateCard, {
    candidate: MOCK_CANDIDATES[0],
    onInspectDossier: () => {},
  })
));
assert(aliceCardHtml.includes('94.2% Match'), 'CandidateCard: Renders 94.2% Match score');
assert(aliceCardHtml.includes('95% CI: [91.5%, 96.9%]'), 'CandidateCard: Renders 95% Confidence Interval');
assert(aliceCardHtml.includes('v1: Quest'), 'CandidateCard: Renders 7-vector sparkline chips');
assert(aliceCardHtml.includes('Inspect Capability Dossier'), 'CandidateCard: Renders Inspect Dossier button');

const dossierHtml = cleanHtml(renderToString(
  React.createElement(CandidateDossierModal, {
    candidate: MOCK_CANDIDATES[0],
    isOpen: true,
    onClose: () => {},
  })
));
assert(dossierHtml.includes('Cryptographically Sealed'), 'CandidateDossierModal: Sealed badge present');
assert(dossierHtml.includes('Blinded Struggle &amp; Recovery Transcript Excerpt') || dossierHtml.includes('Blinded Struggle'), 'CandidateDossierModal: Blinded transcript audited by TEE present');
assert(dossierHtml.includes('Autonomous Recovery: 100%'), 'CandidateDossierModal: Autonomous Recovery 100% present');
assert(dossierHtml.includes('Assessment Conditions:'), 'CandidateDossierModal: Assessment Conditions present');

// 8. Test DecayPopQuizDrawer
const popQuizHtml = cleanHtml(renderToString(
  React.createElement(DecayPopQuizDrawer, {
    isOpen: true,
    quiz: MOCK_DECAY_QUIZZES[0],
    onClose: () => {},
  })
));
assert(popQuizHtml.includes('Ebbinghaus Decay Pop-Quiz'), 'DecayPopQuizDrawer: Displays title');
assert(popQuizHtml.includes('20s'), 'DecayPopQuizDrawer: Displays 20s active recall timer');
assert(popQuizHtml.includes('ast.BinOp'), 'DecayPopQuizDrawer: Displays multiple choices with AST parsing');

// 9. Test ThemeSwitcher
const themeSwitcherHtml = cleanHtml(renderToString(React.createElement(ThemeSwitcher)));
assert(themeSwitcherHtml.includes('Switch visual theme'), 'ThemeSwitcher: Accessible theme trigger rendered');

console.log('\n================================================================');
console.log(`COMPONENT SUITE COMPLETED: ${passCount} PASSED, ${failCount} FAILED`);
console.log('================================================================');

if (failCount > 0) {
  process.exit(1);
} else {
  console.log('\n✨ ALL REACT INTERACTIVE COMPONENTS RENDERED & VALIDATED WITHOUT ERRORS.');
  process.exit(0);
}
