import { DecayPopQuizPayload } from '../types/decay';

export const MOCK_DECAY_QUIZZES: DecayPopQuizPayload[] = [
  {
    quizId: 'quiz-ai-swe-ast-01',
    conceptId: 'cap-ai-swe',
    conceptName: 'AI-Assisted SWE & AST Mutation',
    currentRetention: 0.48,
    previousHalfLifeDays: 2.4,
    questionText: 'When parsing Python source code into an Abstract Syntax Tree (AST), which node type encapsulates binary arithmetic expressions (such as `a + b` or `x * y`)?',
    codeSnippet: 'import ast\nparsed_tree = ast.parse("x + y * 2")\n# What is the root node of the binary operator?',
    timeLimitSec: 20,
    choices: [
      {
        id: 'choice-a',
        text: 'ast.FunctionDef',
        isCorrect: false,
        explanation: 'ast.FunctionDef represents function definitions (e.g. def foo():), not arithmetic expressions.',
      },
      {
        id: 'choice-b',
        text: 'ast.BinOp (Binary Operator with left, op, and right fields)',
        isCorrect: true,
        explanation: 'ast.BinOp encapsulates binary operators such as Add, Sub, Mult, with left operand, operator type, and right operand sub-nodes.',
      },
      {
        id: 'choice-c',
        text: 'ast.Call',
        isCorrect: false,
        explanation: 'ast.Call represents function invocations such as f(x), not infix binary operators.',
      },
      {
        id: 'choice-d',
        text: 'ast.Name',
        isCorrect: false,
        explanation: 'ast.Name represents identifier references (variable names), which are leaf sub-nodes inside expressions.',
      },
    ],
  },
  {
    quizId: 'quiz-zk-fri-01',
    conceptId: 'cap-zk-proofs',
    conceptName: 'ZK Proof Verification & FRI Protocol',
    currentRetention: 0.52,
    previousHalfLifeDays: 3.1,
    questionText: 'In the FRI (Fast Reed-Solomon IOPP) protocol, what operation allows the prover to reduce degree-d polynomial evaluations to degree-d/2 in each round?',
    timeLimitSec: 20,
    choices: [
      {
        id: 'choice-fri-a',
        text: 'Random Linear Combination of even and odd component polynomials with verifier challenge alpha',
        isCorrect: true,
        explanation: 'FRI decomposes f(x) = g(x^2) + x * h(x^2) and folds via f\'(y) = g(y) + alpha * h(y), halving the degree in each interactive round.',
      },
      {
        id: 'choice-fri-b',
        text: 'Zero-knowledge blinding via salt addition',
        isCorrect: false,
        explanation: 'Blinding adds randomness for zero-knowledge but does not achieve degree-halving polynomial folding.',
      },
      {
        id: 'choice-fri-c',
        text: 'Modular exponentiation over secp256k1',
        isCorrect: false,
        explanation: 'FRI operates over Reed-Solomon codewords and finite fields, not elliptic curve group exponentiation.',
      },
      {
        id: 'choice-fri-d',
        text: 'Merkle tree root hashing',
        isCorrect: false,
        explanation: 'Merkle trees commit to the codeword evaluations, but the algebraic folding happens via polynomial decomposition.',
      },
    ],
  },
];
