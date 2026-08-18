'use client';

import React, { useState, useEffect, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
  SendHorizontal,
  Sparkles,
  Zap,
  CheckCircle2,
  Brain,
  ShieldCheck,
  RotateCcw,
  MessageSquare,
  HelpCircle,
  Volume2,
  VolumeX,
  Mic,
} from 'lucide-react';
import { SocraticMessage, SocraticSession } from '../types/socratic';
import { MOCK_CHAT_SESSION, PRESET_INQUIRY_PROMPTS } from '../data/mockChatSessions';
import { ThinkingSkeleton } from './ThinkingSkeleton';
import { WaveformVisualizer } from './WaveformVisualizer';
import { FeynmanModeModal } from './FeynmanModeModal';
import { PoTIBreakdown } from '../types/feynman';

interface SocraticChatProps {
  initialSession?: SocraticSession;
  onOpenSkillGraph?: () => void;
}

export const SocraticChat: React.FC<SocraticChatProps> = ({
  initialSession = MOCK_CHAT_SESSION,
  onOpenSkillGraph,
}) => {
  const [session, setSession] = useState<SocraticSession>(initialSession);
  const [inputText, setInputText] = useState<string>('');
  const [isThinking, setIsThinking] = useState<boolean>(false);
  const [thinkingStage, setThinkingStage] = useState<
    'EPISTEMIC_BOUNDS' | 'DEFLECTION_DAG' | 'CAUSAL_VERIFICATION'
  >('EPISTEMIC_BOUNDS');
  const [streamingText, setStreamingText] = useState<string>('');
  const [isFeynmanOpen, setIsFeynmanOpen] = useState<boolean>(false);
  const [generatingAudioId, setGeneratingAudioId] = useState<string | null>(null);
  const [generatedAudioIds, setGeneratedAudioIds] = useState<Set<string>>(new Set());

  const messagesEndRef = useRef<HTMLDivElement | null>(null);

  const handleGenerateAudio = (msgId: string) => {
    setGeneratingAudioId(msgId);
    // Simulate network request to TTS API
    setTimeout(() => {
      setGeneratedAudioIds((prev) => {
        const newSet = new Set(prev);
        newSet.add(msgId);
        return newSet;
      });
      setGeneratingAudioId(null);
    }, 1500);
  };

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [session.messages, isThinking, streamingText]);

  // Handle message submission
  const handleSendMessage = (textToSend?: string) => {
    const text = (textToSend || inputText).trim();
    if (!text || isThinking || streamingText) return;

    const userMsg: SocraticMessage = {
      id: `msg-learner-${Date.now()}`,
      speaker: 'learner',
      text,
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
    };

    setSession((prev) => ({
      ...prev,
      messages: [...prev.messages, userMsg],
    }));
    setInputText('');

    // Trigger AI thinking state
    setIsThinking(true);
    setThinkingStage('EPISTEMIC_BOUNDS');

    setTimeout(() => {
      setThinkingStage('DEFLECTION_DAG');
    }, 600);

    setTimeout(() => {
      setThinkingStage('CAUSAL_VERIFICATION');
    }, 1100);

    // After thinking, simulate stream
    setTimeout(() => {
      setIsThinking(false);
      simulateAIResponse(text);
    }, 1600);
  };

  const simulateAIResponse = (userQuery: string) => {
    let fullResponse = '';
    let suggestedChips: string[] = [];

    if (userQuery.toLowerCase().includes('kahn')) {
      fullResponse =
        "Kahn's algorithm maintains an in-degree array and a FIFO queue of zero in-degree vertices. As each node is dequeued, we decrement its neighbors' in-degrees. If a cycle exists, cyclic vertices never hit in-degree zero and remain trapped. What data structure optimization ensures this runs in O(V + E) time?";
      suggestedChips = [
        'Adjacency list with linear array for in-degrees',
        'How does Tarjan compare in single-pass DFS?',
        '⚡ Test via Feynman Reverse-Teaching',
      ];
    } else if (userQuery.toLowerCase().includes('tarjan') || userQuery.toLowerCase().includes('scc')) {
      fullResponse =
        "Tarjan's SCC algorithm assigns discovery times (tin) and low-link values (low) during a single DFS. When low[u] == tin[u], vertex u is the root of a Strongly Connected Component. In our Socratic DAG manifold, collapsing these SCCs yields a pure Directed Acyclic Graph. How would you formulate the condition where an edge (u, v) minimizes low[u]?";
      suggestedChips = [
        'low[u] = min(low[u], tin[v]) for active stack ancestors',
        'Why does Kosaraju need two DFS passes instead of one?',
        'Verify proof with Lean 4 CAS engine',
      ];
    } else {
      fullResponse =
        `A profound observation! Notice how this directly influences the prerequisite invariant in our capability graph. By verifying that the directed edges form an acyclic topological ordering, we ensure learners cannot encounter concepts without their foundational axioms. How would you test this invariant against adversarial edge insertions?`;
      suggestedChips = [
        'Check for backward reachability in O(V+E)',
        'Maintain dynamic topological order via incremental cycle detection',
        '⚡ Challenge in Timed-Feynman Mode',
      ];
    }

    // Stream the text word-by-word
    const words = fullResponse.split(' ');
    let currentIdx = 0;
    setStreamingText('');

    const streamInterval = setInterval(() => {
      if (currentIdx < words.length) {
        setStreamingText((prev) => (prev ? `${prev} ${words[currentIdx]}` : words[currentIdx]));
        currentIdx++;
      } else {
        clearInterval(streamInterval);
        const aiMsg: SocraticMessage = {
          id: `msg-tutor-${Date.now()}`,
          speaker: 'socratic_tutor',
          text: fullResponse,
          timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
          bloom_level: 5,
          epistemic_confidence: 0.99,
          sycophantic_drift_score: 0.02,
          hasAudio: Math.random() > 0.5, // Simulate LLM deciding if audio is needed
          suggested_inquiry_chips: suggestedChips,
        };
        setSession((prev) => ({
          ...prev,
          messages: [...prev.messages, aiMsg],
        }));
        setStreamingText('');
      }
    }, 45);
  };

  const handleFeynmanSuccess = (poti: PoTIBreakdown, explanation: string) => {
    const feynmanMsg: SocraticMessage = {
      id: `msg-feynman-${Date.now()}`,
      speaker: 'system',
      text: `⚡ Feynman Reverse-Teaching Attestation Recorded!\nPoTI Score: ${(poti.overall_score * 100).toFixed(1)}% | Clarity: ${(poti.clarity_score * 100).toFixed(0)}% | Misconception Repair: ${(poti.repair_score * 100).toFixed(0)}%\n\nSummary: "${explanation.slice(0, 140)}..."`,
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
    };

    setSession((prev) => ({
      ...prev,
      currentCompetence: Math.min(1.0, prev.currentCompetence + 0.02),
      messages: [...prev.messages, feynmanMsg],
    }));
  };

  return (
    <div className="flex flex-col h-full w-full rounded-2xl bg-card border border-border shadow-card overflow-hidden">
      {/* Session Header */}
      <div className="flex flex-wrap items-center justify-between gap-3 px-6 py-4 border-b border-border bg-surface/70">
        <div className="flex items-center gap-3">
          <div className="p-2.5 rounded-xl bg-accent-subtle text-accent border border-accent/20">
            <Sparkles className="w-5 h-5" />
          </div>
          <div>
            <div className="flex items-center gap-2">
              <h2 className="font-semibold text-foreground text-sm sm:text-base">
                {session.conceptName}
              </h2>
              <span className="text-[10px] font-medium px-2 py-0.5 rounded-full bg-success-subtle text-success border border-success/30">
                Advanced Level
              </span>
            </div>
            <p className="text-xs text-foreground-secondary flex items-center gap-2 mt-0.5">
              <span>Socratic Tutor</span>
              <span>•</span>
              <span className="font-medium text-accent">
                Competence: {(session.currentCompetence * 100).toFixed(0)}%
              </span>
            </p>
          </div>
        </div>

        {/* Header Action Buttons */}
        <div className="flex items-center gap-2 ml-auto">
          <button
            type="button"
            onClick={() => setIsFeynmanOpen(true)}
            className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-warning-subtle text-warning border border-warning/30 hover:bg-warning/20 font-medium text-xs transition-colors"
          >
            <Zap className="w-3.5 h-3.5 fill-current" />
            <span>Feynman Challenge</span>
          </button>

          {onOpenSkillGraph && (
            <button
              type="button"
              onClick={onOpenSkillGraph}
              className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-surface hover:bg-surface/80 text-foreground-secondary border border-border text-xs font-medium transition-colors"
            >
              <span>View in DAG ↗</span>
            </button>
          )}
        </div>
      </div>

      {/* Chat Messages Transcript */}
      <div className="flex-1 p-4 sm:p-6 overflow-y-auto space-y-4 bg-background/50">
        {session.messages.map((msg) => (
          <motion.div
            key={msg.id}
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.2 }}
            className={`flex flex-col ${
              msg.speaker === 'learner'
                ? 'items-end'
                : msg.speaker === 'system'
                ? 'items-center'
                : 'items-start'
            }`}
          >
            {/* System Milestone Box */}
            {msg.speaker === 'system' ? (
              <div className="w-full max-w-xl p-3.5 rounded-xl bg-accent-subtle/40 border border-accent/30 text-xs text-foreground space-y-1 my-2">
                <div className="flex items-center gap-1.5 font-semibold text-accent">
                  <ShieldCheck className="w-4 h-4" />
                  <span>Attestation Verified</span>
                </div>
                <p className="whitespace-pre-line text-foreground-secondary">{msg.text}</p>
              </div>
            ) : (
              <div
                className={`max-w-[85%] sm:max-w-[75%] rounded-2xl p-4 space-y-2.5 ${
                  msg.speaker === 'learner'
                    ? 'bg-accent text-white rounded-br-none shadow-subtle'
                    : 'bg-card border border-border/80 text-foreground rounded-bl-none shadow-subtle'
                }`}
              >
                {/* Message Timestamp */}
                <div className={`flex items-center text-[10px] opacity-70 font-mono mb-1 ${
                  msg.speaker === 'learner' ? 'justify-end' : 'justify-start'
                }`}>
                  <span>{msg.timestamp}</span>
                </div>

                {/* Message Body */}
                <div className="text-sm leading-relaxed whitespace-pre-wrap">{msg.text}</div>



                {/* Audio Generation / Playback UI */}
                {msg.speaker === 'socratic_tutor' && (
                  <div className="pt-2 flex items-center justify-start">
                    {(msg.hasAudio || generatedAudioIds.has(msg.id)) ? (
                      <div className="w-full">
                        <WaveformVisualizer totalDuration={38} />
                      </div>
                    ) : (
                      <button
                        type="button"
                        onClick={() => handleGenerateAudio(msg.id)}
                        disabled={generatingAudioId === msg.id}
                        className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-surface hover:bg-card-hover border border-border text-[11px] text-foreground-secondary hover:text-accent font-medium transition-colors"
                      >
                        {generatingAudioId === msg.id ? (
                          <>
                            <div className="w-3 h-3 border-2 border-accent border-t-transparent rounded-full animate-spin" />
                            <span>Generating Audio...</span>
                          </>
                        ) : (
                          <>
                            <Volume2 className="w-3.5 h-3.5" />
                            <span>Generate Audio</span>
                          </>
                        )}
                      </button>
                    )}
                  </div>
                )}

                {/* Suggested Inquiry Chips */}
                {msg.suggested_inquiry_chips && msg.suggested_inquiry_chips.length > 0 && (
                  <div className="pt-2 flex flex-wrap gap-1.5">
                    {msg.suggested_inquiry_chips.map((chip, idx) => (
                      <button
                        key={idx}
                        type="button"
                        onClick={() => {
                          if (chip.includes('Feynman')) {
                            setIsFeynmanOpen(true);
                          } else {
                            handleSendMessage(chip);
                          }
                        }}
                        className="px-2.5 py-1 rounded-lg bg-surface hover:bg-card-hover border border-border text-[11px] text-foreground-secondary hover:text-accent font-medium transition-colors text-left"
                      >
                        {chip}
                      </button>
                    ))}
                  </div>
                )}
              </div>
            )}
          </motion.div>
        ))}

        {/* Thinking Skeleton State */}
        {isThinking && (
          <div className="flex flex-col items-start">
            <ThinkingSkeleton stage={thinkingStage} />
          </div>
        )}

        {/* Streaming Simulated Text */}
        {streamingText && (
          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            className="flex flex-col items-start"
          >
            <div className="max-w-[85%] sm:max-w-[75%] rounded-2xl rounded-bl-none p-4 bg-card border border-border/80 text-foreground shadow-subtle space-y-2">
              <div className="text-[11px] opacity-80 font-mono text-accent">
                Thinking...
              </div>
              <div className="text-sm leading-relaxed">
                {streamingText}
                <span className="inline-block w-1.5 h-4 ml-1 bg-accent animate-pulse align-middle" />
              </div>
            </div>
          </motion.div>
        )}

        <div ref={messagesEndRef} />
      </div>

      {/* Preset Inquiries Bar */}
      <div className="px-4 py-2 border-t border-border bg-surface/40 flex items-center gap-2 overflow-x-auto text-xs">
        <span className="text-foreground-muted font-mono whitespace-nowrap text-[11px]">
          Preset Inquiries:
        </span>
        {PRESET_INQUIRY_PROMPTS.map((prompt, i) => (
          <button
            key={i}
            type="button"
            onClick={() => handleSendMessage(prompt)}
            disabled={isThinking || Boolean(streamingText)}
            className="px-2.5 py-1 rounded-full bg-card hover:bg-surface border border-border whitespace-nowrap text-foreground-secondary hover:text-foreground text-[11px] transition-colors disabled:opacity-50"
          >
            {prompt}
          </button>
        ))}
      </div>

      {/* Input Form Bar */}
      <div className="p-4 border-t border-border bg-card">
        <form
          onSubmit={(e) => {
            e.preventDefault();
            handleSendMessage();
          }}
          className="flex items-center gap-2.5"
        >
          <input
            type="text"
            value={inputText}
            onChange={(e) => setInputText(e.target.value)}
            placeholder="Formulate your reasoning, proof step, or inquiry..."
            disabled={isThinking || Boolean(streamingText)}
            className="flex-1 py-3 px-4 rounded-xl bg-surface border border-border focus:outline-none focus:ring-2 focus:ring-accent/50 text-foreground text-sm placeholder:text-foreground-muted disabled:opacity-50"
          />

          <button
            type="button"
            className="p-3 rounded-xl bg-surface border border-border text-foreground-muted hover:text-foreground hover:bg-surface-hover transition-colors shadow-subtle shrink-0"
            aria-label="Use voice input"
          >
            <Mic className="w-5 h-5" />
          </button>

          <button
            type="submit"
            disabled={!inputText.trim() || isThinking || Boolean(streamingText)}
            className="p-3 rounded-xl bg-accent text-white hover:bg-accent-hover disabled:opacity-50 disabled:cursor-not-allowed transition-colors shadow-subtle shrink-0"
            aria-label="Send response"
          >
            <SendHorizontal className="w-5 h-5" />
          </button>
        </form>
      </div>

      {/* Feynman Mode Interactive Modal */}
      <FeynmanModeModal
        isOpen={isFeynmanOpen}
        conceptId={session.conceptId}
        conceptName={session.conceptName}
        onClose={() => setIsFeynmanOpen(false)}
        onSuccess={handleFeynmanSuccess}
      />
    </div>
  );
};
