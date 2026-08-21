'use client';

import React, { useState, useEffect, useRef, useCallback } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
  Zap,
  Clock,
  CheckCircle2,
  X,
  Sparkles,
  Award,
  AlertCircle,
  HelpCircle,
} from 'lucide-react';
import confetti from 'canvas-confetti';
import { FeynmanPersona, PoTIBreakdown } from '../types/feynman';
import { evaluateFeynmanExplanation } from '../lib/potiCalculator';
import { formatTime } from '../lib/utils';

interface FeynmanModeModalProps {
  isOpen: boolean;
  conceptId: string;
  conceptName: string;
  onClose: () => void;
  onSuccess?: (poti: PoTIBreakdown, explanation: string) => void;
}

export const FeynmanModeModal: React.FC<FeynmanModeModalProps> = ({
  isOpen,
  conceptId,
  conceptName,
  onClose,
  onSuccess,
}) => {
  const [phase, setPhase] = useState<'CONFIG' | 'ACTIVE' | 'EVALUATION'>('CONFIG');
  const [timeLimit, setTimeLimit] = useState<number>(60);
  const [remainingTime, setRemainingTime] = useState<number>(60);
  const [persona, setPersona] = useState<FeynmanPersona>('eli10');
  const [explanation, setExplanation] = useState<string>('');
  const [isEvaluating, setIsEvaluating] = useState<boolean>(false);
  const [evaluation, setEvaluation] = useState<PoTIBreakdown | null>(null);

  const timerRef = useRef<NodeJS.Timeout | null>(null);

  // Reset state on open
  useEffect(() => {
    if (isOpen) {
      setPhase('CONFIG');
      setRemainingTime(timeLimit);
      setExplanation('');
      setEvaluation(null);
      setIsEvaluating(false);
    }
  }, [isOpen, timeLimit]);

  const handleComplete = useCallback(() => {
    if (timerRef.current) clearInterval(timerRef.current);
    setIsEvaluating(true);
    setPhase('EVALUATION');

    setTimeout(() => {
      const result = evaluateFeynmanExplanation(explanation, conceptName, persona);
      setEvaluation(result);
      setIsEvaluating(false);

      if (result.overall_score >= 0.85) {
        try {
          confetti({
            particleCount: 80,
            spread: 70,
            origin: { y: 0.6 },
          });
        } catch {
          // ignore confetti if not available
        }
      }

      if (onSuccess) {
        onSuccess(result, explanation);
      }
    }, 900);
  }, [explanation, conceptName, persona, onSuccess]);

  // Countdown timer logic
  useEffect(() => {
    if (phase === 'ACTIVE') {
      timerRef.current = setInterval(() => {
        setRemainingTime((prev) => {
          if (prev <= 1) {
            clearInterval(timerRef.current!);
            handleComplete();
            return 0;
          }
          return prev - 1;
        });
      }, 1000);
    } else {
      if (timerRef.current) clearInterval(timerRef.current);
    }

    return () => {
      if (timerRef.current) clearInterval(timerRef.current);
    };
  }, [phase, handleComplete]);

  const handleStart = () => {
    setRemainingTime(timeLimit);
    setPhase('ACTIVE');
  };

  if (!isOpen) return null;

  return (
    <AnimatePresence>
      <div className="fixed inset-0 z-50 flex items-center justify-center p-4">
        {/* Backdrop Blur */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          onClick={onClose}
          className="fixed inset-0 bg-black/60 backdrop-blur-md"
        />

        {/* Modal Window */}
        <motion.div
          initial={{ opacity: 0, scale: 0.95, y: 20 }}
          animate={{ opacity: 1, scale: 1, y: 0 }}
          exit={{ opacity: 0, scale: 0.95, y: 20 }}
          transition={{ type: 'spring', damping: 24, stiffness: 300 }}
          className="relative w-full max-w-2xl bg-card border border-border/80 rounded-2xl shadow-card overflow-hidden z-10 flex flex-col max-h-[90vh]"
        >
          {/* Header */}
          <div className="flex items-center justify-between px-6 py-4 border-b border-border bg-surface/50">
            <div className="flex items-center gap-2.5">
              <div className="p-2 rounded-xl bg-warning-subtle text-warning border border-warning/30">
                <Zap className="w-5 h-5" />
              </div>
              <div>
                <h3 className="font-semibold text-foreground text-base flex items-center gap-2">
                  Timed-Feynman Reverse-Teaching
                  <span className="text-[10px] uppercase font-mono px-2 py-0.5 rounded-full bg-accent-subtle text-accent border border-accent/20">
                    PoTI Calibrator
                  </span>
                </h3>
                <p className="text-xs text-foreground-secondary">
                  Target Concept: <span className="font-medium text-foreground">{conceptName}</span>
                </p>
              </div>
            </div>
            <button
              type="button"
              onClick={onClose}
              className="p-1.5 rounded-lg text-foreground-muted hover:text-foreground hover:bg-surface transition-colors"
            >
              <X className="w-5 h-5" />
            </button>
          </div>

          {/* Modal Body */}
          <div className="p-6 overflow-y-auto space-y-5">
            {phase === 'CONFIG' && (
              <div className="space-y-5">
                <div className="p-4 rounded-xl bg-surface/60 border border-border text-xs text-foreground-secondary space-y-2">
                  <p className="font-medium text-foreground">
                    💡 The Lobotomized Turing Novice Protocol
                  </p>
                  <p>
                    Explain the mechanism of this concept to a simulated novice. The engine tests
                    first-principles intuition, causal chains, and anti-sycophantic resistance.
                  </p>
                </div>

                {/* Timer Duration Selection */}
                <div>
                  <label className="block text-xs font-semibold text-foreground uppercase tracking-wider mb-2">
                    Select Time Envelope
                  </label>
                  <div className="grid grid-cols-3 gap-3">
                    {[
                      { sec: 60, label: '60s Express', desc: 'Rapid intuition check' },
                      { sec: 120, label: '120s Standard', desc: 'Balanced causal breakdown' },
                      { sec: 180, label: '180s Deep', desc: 'Comprehensive derivation' },
                    ].map((item) => (
                      <button
                        key={item.sec}
                        type="button"
                        onClick={() => {
                          setTimeLimit(item.sec);
                          setRemainingTime(item.sec);
                        }}
                        className={`p-3 rounded-xl border text-left transition-all ${
                          timeLimit === item.sec
                            ? 'bg-accent/10 border-accent text-accent font-medium shadow-sm'
                            : 'bg-surface/50 border-border text-foreground-secondary hover:border-border-subtle'
                        }`}
                      >
                        <div className="flex items-center gap-1.5 text-xs font-semibold">
                          <Clock className="w-3.5 h-3.5" />
                          {item.label}
                        </div>
                        <div className="text-[11px] text-foreground-muted mt-1">{item.desc}</div>
                      </button>
                    ))}
                  </div>
                </div>

                {/* Persona Mode Selection */}
                <div>
                  <label className="block text-xs font-semibold text-foreground uppercase tracking-wider mb-2">
                    Novice Persona Mode
                  </label>
                  <div className="grid grid-cols-2 gap-2.5">
                    {[
                      { id: 'eli10', title: 'ELI10 (Explain Like I\'m 10)', desc: 'Zero jargon, purely everyday intuition' },
                      { id: 'analogy', title: 'Physical Analogy', desc: 'Isomorphic real-world mechanical mapping' },
                      { id: 'causal_derivation', title: 'Causal Derivation', desc: 'Step-by-step invariant reasoning' },
                      { id: 'failure_mode', title: 'Failure Mode Defense', desc: 'Explaining edge-case breakdowns' },
                    ].map((p) => (
                      <button
                        key={p.id}
                        type="button"
                        onClick={() => setPersona(p.id as FeynmanPersona)}
                        className={`p-3 rounded-xl border text-left transition-all ${
                          persona === p.id
                            ? 'bg-accent/10 border-accent text-accent font-medium'
                            : 'bg-surface/50 border-border text-foreground-secondary hover:border-border-subtle'
                        }`}
                      >
                        <div className="text-xs font-semibold">{p.title}</div>
                        <div className="text-[11px] text-foreground-muted mt-0.5">{p.desc}</div>
                      </button>
                    ))}
                  </div>
                </div>

                <div className="pt-2">
                  <button
                    type="button"
                    onClick={handleStart}
                    className="w-full py-3 px-4 rounded-xl bg-accent text-white font-medium text-sm flex items-center justify-center gap-2 shadow-subtle hover:bg-accent-hover transition-colors"
                  >
                    <Zap className="w-4 h-4 fill-current" />
                    Start {timeLimit}s Feynman Challenge
                  </button>
                </div>
              </div>
            )}

            {phase === 'ACTIVE' && (
              <div className="space-y-4">
                {/* Active Header with Timer & Persona */}
                <div className="flex items-center justify-between p-3 rounded-xl bg-surface/70 border border-border">
                  <div className="text-xs">
                    <span className="text-foreground-muted">Persona:</span>{' '}
                    <span className="font-semibold text-foreground capitalize">
                      {persona.replace('_', ' ')}
                    </span>
                  </div>
                  <div
                    className={`flex items-center gap-1.5 px-3 py-1 rounded-full font-mono text-xs font-bold ${
                      remainingTime <= 10
                        ? 'bg-danger-subtle text-danger animate-pulse border border-danger/30'
                        : 'bg-accent-subtle text-accent border border-accent/20'
                    }`}
                  >
                    <Clock className="w-3.5 h-3.5" />
                    <span>{formatTime(remainingTime)}</span>
                  </div>
                </div>

                {/* Scratchpad Textarea */}
                <div>
                  <label className="block text-xs font-medium text-foreground-secondary mb-1.5">
                    Your First-Principles Explanation:
                  </label>
                  <textarea
                    rows={7}
                    value={explanation}
                    onChange={(e) => setExplanation(e.target.value)}
                    placeholder="Explain how the mechanism works from scratch. Avoid evasive filler..."
                    className="w-full p-4 rounded-xl bg-surface/60 border border-border focus:outline-none focus:ring-2 focus:ring-accent/50 text-foreground text-sm font-sans placeholder:text-foreground-muted/60 resize-none"
                    autoFocus
                  />
                  <div className="flex justify-between text-[11px] text-foreground-muted mt-1 px-1">
                    <span>Words: {explanation.trim().split(/\s+/).filter(Boolean).length}</span>
                    <span>No AI assistance • TEE Enclave Monitored</span>
                  </div>
                </div>

                <div className="flex gap-3 pt-2">
                  <button
                    type="button"
                    onClick={handleComplete}
                    disabled={!explanation.trim()}
                    className="flex-1 py-3 px-4 rounded-xl bg-success text-white font-medium text-sm flex items-center justify-center gap-2 shadow-subtle hover:bg-success/90 disabled:opacity-50 disabled:cursor-not-allowed transition-all"
                  >
                    <CheckCircle2 className="w-4 h-4" />
                    Submit for PoTI Evaluation
                  </button>
                  <button
                    type="button"
                    onClick={onClose}
                    className="py-3 px-4 rounded-xl bg-surface hover:bg-surface/80 text-foreground-secondary font-medium text-sm border border-border transition-colors"
                  >
                    Cancel
                  </button>
                </div>
              </div>
            )}

            {phase === 'EVALUATION' && (
              <div className="space-y-5">
                {isEvaluating ? (
                  <div className="py-12 text-center space-y-3">
                    <motion.div
                      animate={{ rotate: 360 }}
                      transition={{ duration: 2, repeat: Infinity, ease: 'linear' }}
                      className="w-10 h-10 border-3 border-accent border-t-transparent rounded-full mx-auto"
                    />
                    <p className="text-sm font-medium text-foreground">
                      Running Proof of Teaching Insight (PoTI) verification...
                    </p>
                    <p className="text-xs text-foreground-muted">
                      Checking causal mechanism, clarity vectors, and anti-sycophancy invariance
                    </p>
                  </div>
                ) : (
                  evaluation && (
                    <motion.div
                      initial={{ opacity: 0, y: 10 }}
                      animate={{ opacity: 1, y: 0 }}
                      className="space-y-4"
                    >
                      {/* Overall PoTI Score Banner */}
                      <div className="p-4 rounded-2xl bg-surface/70 border border-border flex items-center justify-between">
                        <div>
                          <div className="text-xs text-foreground-muted font-mono">
                            {evaluation.formula_repr}
                          </div>
                          <div className="text-xl font-bold text-foreground mt-0.5 flex items-center gap-2">
                            <span>PoTI Score: {(evaluation.overall_score * 100).toFixed(1)}%</span>
                            {evaluation.overall_score >= 0.85 && (
                              <span className="flex items-center gap-1 text-xs font-semibold px-2 py-0.5 rounded-full bg-success-subtle text-success border border-success/30">
                                <Award className="w-3 h-3" /> Demonstrated Competence
                              </span>
                            )}
                          </div>
                        </div>
                        <div className="w-14 h-14 rounded-2xl bg-accent/10 border border-accent/30 flex items-center justify-center text-accent font-bold text-lg font-mono">
                          {evaluation.overall_score.toFixed(2)}
                        </div>
                      </div>

                      {/* Vector 4 Metric Breakdown Bars */}
                      <div className="space-y-2.5 p-4 rounded-xl bg-card border border-border/80">
                        <div className="text-xs font-semibold text-foreground uppercase tracking-wider mb-2">
                          Evidence Vector Decompositions
                        </div>

                        <div>
                          <div className="flex justify-between text-xs mb-1">
                            <span className="text-foreground-secondary">Clarity</span>
                            <span className="font-mono font-medium">
                              {(evaluation.clarity_score * 100).toFixed(0)}%
                            </span>
                          </div>
                          <div className="h-2 bg-surface rounded-full overflow-hidden">
                            <motion.div
                              initial={{ width: 0 }}
                              animate={{ width: `${evaluation.clarity_score * 100}%` }}
                              className="h-full bg-accent rounded-full"
                            />
                          </div>
                        </div>

                        <div>
                          <div className="flex justify-between text-xs mb-1">
                            <span className="text-foreground-secondary">Misconception Repair</span>
                            <span className="font-mono font-medium">
                              {(evaluation.repair_score * 100).toFixed(0)}%
                            </span>
                          </div>
                          <div className="h-2 bg-surface rounded-full overflow-hidden">
                            <motion.div
                              initial={{ width: 0 }}
                              animate={{ width: `${evaluation.repair_score * 100}%` }}
                              className="h-full bg-success rounded-full"
                            />
                          </div>
                        </div>

                        <div>
                          <div className="flex justify-between text-xs mb-1">
                            <span className="text-foreground-secondary">Logical Axiom Fit</span>
                            <span className="font-mono font-medium">
                              {(evaluation.logic_score * 100).toFixed(0)}%
                            </span>
                          </div>
                          <div className="h-2 bg-surface rounded-full overflow-hidden">
                            <motion.div
                              initial={{ width: 0 }}
                              animate={{ width: `${evaluation.logic_score * 100}%` }}
                              className="h-full bg-warning rounded-full"
                            />
                          </div>
                        </div>

                        <div>
                          <div className="flex justify-between text-xs mb-1">
                            <span className="text-foreground-secondary">Sycophancy Penalty</span>
                            <span className="font-mono font-medium text-danger">
                              -{(evaluation.sycophancy_penalty * 100).toFixed(0)}%
                            </span>
                          </div>
                          <div className="h-2 bg-surface rounded-full overflow-hidden">
                            <motion.div
                              initial={{ width: 0 }}
                              animate={{ width: `${evaluation.sycophancy_penalty * 100}%` }}
                              className="h-full bg-danger rounded-full"
                            />
                          </div>
                        </div>
                      </div>

                      {/* Feedback Points */}
                      <div className="space-y-1.5 text-xs">
                        {evaluation.feedback_points.map((pt, i) => (
                          <div
                            key={i}
                            className="flex items-start gap-2 p-2 rounded-lg bg-surface/50 text-foreground-secondary"
                          >
                            <Sparkles className="w-3.5 h-3.5 text-accent shrink-0 mt-0.5" />
                            <span>{pt}</span>
                          </div>
                        ))}
                      </div>

                      {/* Action */}
                      <div className="pt-2">
                        <button
                          type="button"
                          onClick={onClose}
                          className="w-full py-2.5 px-4 rounded-xl bg-accent text-white font-medium text-sm hover:bg-accent-hover transition-colors"
                        >
                          Continue Socratic Dialogue
                        </button>
                      </div>
                    </motion.div>
                  )
                )}
              </div>
            )}
          </div>
        </motion.div>
      </div>
    </AnimatePresence>
  );
};
