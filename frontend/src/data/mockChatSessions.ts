import { SocraticSession, SocraticMessage } from '../types/socratic';

export const MOCK_CHAT_SESSION: SocraticSession = {
  sessionId: 'session-dag-topo-01',
  conceptId: 'cap-graph-algos',
  conceptName: 'Graph Algorithms & DAG Traversal',
  currentCompetence: 0.94,
  sycophanticDriftScore: 0.02,
  isStreaming: false,
  isThinking: false,
  messages: [
    {
      id: 'msg-1',
      speaker: 'socratic_tutor',
      text: "Welcome! Let's examine topological sorting in directed graphs. Suppose we perform a Depth-First Search (DFS) traversal on a directed graph G. If we discover a directed back-edge from vertex u to an ancestor v in the recursion stack, what algebraic invariant does this establish regarding cycle existence?",
      timestamp: '11:20 AM',
      bloom_level: 4,
      epistemic_confidence: 0.98,
      sycophantic_drift_score: 0.01,
      suggested_inquiry_chips: [
        'A back-edge directly proves the existence of a directed cycle.',
        'Does the vertex coloring (White, Gray, Black) guarantee back-edge identification?',
        'Can a DAG have a cross-edge or forward-edge?',
      ],
    },
    {
      id: 'msg-2',
      speaker: 'learner',
      text: "Because vertex v is already in the active recursion call stack (colored Gray), there exists a directed path from v to u. The back-edge (u, v) completes a closed directed path from v back to v, proving mathematically that a directed cycle exists. Consequently, no valid topological ordering can exist.",
      timestamp: '11:22 AM',
      cas_verification: {
        engine: 'Lean4',
        expression: 'theorem no_topological_sort_if_cycle (G : DirectedGraph) : HasCycle G -> ¬ HasTopologicalSort G',
        is_valid: true,
        latex_output: '\\forall G, \\text{HasCycle}(G) \\implies \\neg \\text{HasTopoSort}(G)',
        execution_time_ms: 12.4,
      },
    },
    {
      id: 'msg-3',
      speaker: 'socratic_tutor',
      text: "Rigorous proof! Notice that this gives Kahn's algorithm and DFS-based topological sort their foundational correctness: Kahn detects cycles when the in-degree zero queue is exhausted prematurely (|V_visited| < |V|), while DFS detects cycles via Gray vertex collisions. How would you explain Kahn's algorithm in under two sentences to someone who only understands task dependencies?",
      timestamp: '11:23 AM',
      bloom_level: 5,
      epistemic_confidence: 0.99,
      sycophantic_drift_score: 0.02,
      hasAudio: true,
      suggested_inquiry_chips: [
        'Launch Feynman Reflection Mode ⚡',
        'Compare Kahn vs DFS memory complexity in adjacency list',
        'How does Tarjan SCC condensation reduce general graphs to DAGs?',
      ],
    },
  ],
};

export const PRESET_INQUIRY_PROMPTS = [
  'Why does Kahn\'s algorithm fail to sort graphs with mutual circular dependencies?',
  'How does Tarjan\'s Strongly Connected Components algorithm condense a cyclic graph into a DAG?',
  'Explain why Kosaraju\'s algorithm requires transposing the adjacency matrix graph.',
  'What is the difference between back-edges, forward-edges, and cross-edges in DFS tree classification?',
];
