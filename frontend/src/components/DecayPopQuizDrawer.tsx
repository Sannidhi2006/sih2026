'use client';

import React, { useState, useEffect, useRef, useCallback } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
  Clock,
  X,
  AlertTriangle,
  CheckCircle2,
  XCircle,
  TrendingUp,
  Activity,
  ArrowRight,
  Sparkles,
} from 'lucide-react';
import { DecayPopQuizPayload, DecayRecoverySimulationResult } from '../types/decay';
import { MOCK_DECAY_QUIZZES } from '../data/mockDecayQuizzes';
import { generateReboundCurveData } from '../lib/ebbinghaus';

interface DecayPopQuizDrawerProps {
  isOpen: boolean;
  quiz?: DecayPopQuizPayload | null;
  onClose: () => void;
  onCompleted?: (result: DecayRecoverySimulationResult) => void;
}

export const DecayPopQuizDrawer: React.FC<DecayPopQuizDrawerProps> = ({
  isOpen,
  quiz = MOCK_DECAY_QUIZZES[0],
  onClose,
  onCompleted,
}) => {
  const currentQuiz = quiz || MOCK_DECAY_QUIZZES[0];
  const [selectedChoiceId, setSelectedChoiceId] = useState<string | null>(null);
  const [isAnswered, setIsAnswered] = useState<boolean>(false);
  const [remainingSec, setRemainingSec] = useState<number>(currentQuiz.timeLimitSec || 20);
  const [simulationResult, setSimulationResult] =
    useState<DecayRecoverySimulationResult | null>(null);

  const timerRef = useRef<NodeJS.Timeout | null>(null);

  // Reset quiz state when opened
  useEffect(() => {
    if (isOpen) {
      setSelectedChoiceId(null);
      setIsAnswered(false);
      setRemainingSec(currentQuiz.timeLimitSec || 20);
      setSimulationResult(null);
    }
  }, [isOpen, currentQuiz]);

  const handleTimeout = useCallback(() => {
    setIsAnswered(true);
    const result: DecayRecoverySimulationResult = {
      isCorrect: false,
      initialRetention: currentQuiz.currentRetention,
      restoredRetention: currentQuiz.currentRetention,
      oldHalfLifeDays: currentQuiz.previousHalfLifeDays,
      newHalfLifeDays: currentQuiz.previousHalfLifeDays,
      stabilityGainDelta: 0,
      explanation: 'Time expired before answer selection. Prerequisite review recommended.',
      nextRecommendedRecallUtc: new Date(Date.now() + 86400000).toISOString(),
    };
    setSimulationResult(result);
  }, [currentQuiz]);

  // Countdown timer
  useEffect(() => {
    if (isOpen && !isAnswered) {
      timerRef.current = setInterval(() => {
        setRemainingSec((prev) => {
          if (prev <= 1) {
            clearInterval(timerRef.current!);
            handleTimeout();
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
  }, [isOpen, isAnswered, handleTimeout]);

  const handleSelectChoice = (choiceId: string) => {
    if (isAnswered) return;
    if (timerRef.current) clearInterval(timerRef.current);

    setSelectedChoiceId(choiceId);
    setIsAnswered(true);

    const chosen = currentQuiz.choices.find((c) => c.id === choiceId);
    const isCorrect = Boolean(chosen?.isCorrect);

    const oldStability = currentQuiz.previousHalfLifeDays;
    const newStability = isCorrect ? oldStability * 3.25 : oldStability;
    const stabilityGain = isCorrect ? 0.35 : 0;

    const result: DecayRecoverySimulationResult = {
      isCorrect,
      initialRetention: currentQuiz.currentRetention,
      restoredRetention: isCorrect ? 0.98 : currentQuiz.currentRetention,
      oldHalfLifeDays: oldStability,
      newHalfLifeDays: Number(newStability.toFixed(1)),
      stabilityGainDelta: stabilityGain,
      explanation: chosen?.explanation || '',
      nextRecommendedRecallUtc: new Date(
        Date.now() + (isCorrect ? newStability : 1) * 86400000
      ).toISOString(),
    };

    setSimulationResult(result);

    if (onCompleted) {
      onCompleted(result);
    }
  };

  const curveData = generateReboundCurveData(
    currentQuiz.previousHalfLifeDays,
    simulationResult?.newHalfLifeDays || currentQuiz.previousHalfLifeDays * 3.25,
    30
  );

  return (
    <AnimatePresence>
      {isOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4">
          {/* Backdrop Blur */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            onClick={onClose}
            className="fixed inset-0 bg-black/50 backdrop-blur-md"
          />

          {/* Centered Modal Container */}
          <motion.div
            initial={{ opacity: 0, scale: 0.95, y: 10 }}
            animate={{ opacity: 1, scale: 1, y: 0 }}
            exit={{ opacity: 0, scale: 0.95, y: 10 }}
            transition={{ type: 'spring', damping: 26, stiffness: 280, mass: 0.9 }}
            className="relative w-full max-w-lg max-h-[90vh] bg-card backdrop-blur-xl border border-border rounded-2xl shadow-2xl flex flex-col z-10 overflow-hidden"
          >
            {/* Drawer Header */}
            <div className="flex items-center justify-between p-5 border-b border-border bg-surface/50">
              <div className="flex items-center gap-2.5">
                <div className="p-2 rounded-xl bg-warning-subtle text-warning border border-warning/30">
                  <AlertTriangle className="w-5 h-5" />
                </div>
                <div>
                  <h3 className="font-bold text-foreground text-sm flex items-center gap-2">
                    Ebbinghaus Decay Pop-Quiz
                    <span className="text-[10px] font-mono px-2 py-0.5 rounded-full bg-warning-subtle text-warning border border-warning/20">
                      Active Recall
                    </span>
                  </h3>
                  <p className="text-xs text-foreground-secondary">
                    Target Concept: <span className="font-medium text-foreground">{currentQuiz.conceptName}</span>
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

            {/* Drawer Content */}
            <div className="flex-1 p-5 overflow-y-auto space-y-5">
              {/* Status Alert & Timer Banner */}
              <div className="flex items-center justify-between p-3.5 rounded-xl bg-card border border-border shadow-sm">
                <div className="text-xs">
                  <span className="text-foreground font-semibold font-mono">Current Retention:</span>{' '}
                  <span className="font-bold font-mono text-warning">
                    {(currentQuiz.currentRetention * 100).toFixed(0)}%
                  </span>
                  <span className="text-foreground-muted font-mono ml-2">
                    (Half-life: {currentQuiz.previousHalfLifeDays}d)
                  </span>
                </div>

                <div
                  className={`flex items-center gap-1 px-3 py-1 rounded-full font-mono text-xs font-bold ${
                    remainingSec <= 5
                      ? 'bg-danger-subtle text-danger animate-pulse border border-danger/30'
                      : 'bg-accent-subtle text-accent border border-accent/20'
                  }`}
                >
                  <Clock className="w-3.5 h-3.5" />
                  <span>{remainingSec}s</span>
                </div>
              </div>

              {/* Question Box */}
              <div className="p-4 rounded-xl bg-card border border-border/80 space-y-3">
                <h4 className="font-semibold text-sm text-foreground leading-relaxed">
                  {currentQuiz.questionText}
                </h4>

                {currentQuiz.codeSnippet && (
                  <pre className="p-3 rounded-lg bg-surface/90 border border-border text-xs font-mono text-foreground overflow-x-auto">
                    {currentQuiz.codeSnippet}
                  </pre>
                )}
              </div>

              {/* Multiple Choice Options */}
              <div className="space-y-2.5">
                {currentQuiz.choices.map((choice) => {
                  const isSelected = selectedChoiceId === choice.id;
                  const isCorrect = choice.isCorrect;

                  let buttonStyle = 'bg-card hover:bg-surface border-border text-foreground hover:border-accent/60 shadow-sm';

                  if (isAnswered) {
                    if (isCorrect) {
                      buttonStyle = 'bg-success-subtle border-success text-success font-semibold shadow-sm';
                    } else if (isSelected && !isCorrect) {
                      buttonStyle = 'bg-danger-subtle border-danger text-danger font-semibold shadow-sm';
                    } else {
                      buttonStyle = 'bg-card border-border/80 text-foreground-secondary opacity-90';
                    }
                  }

                  return (
                    <button
                      key={choice.id}
                      type="button"
                      disabled={isAnswered}
                      onClick={() => handleSelectChoice(choice.id)}
                      className={`w-full p-3.5 rounded-xl border text-left text-xs transition-all flex items-start justify-between gap-3 ${buttonStyle}`}
                    >
                      <span className="leading-relaxed">{choice.text}</span>
                      {isAnswered && isCorrect && <CheckCircle2 className="w-4 h-4 text-success shrink-0 mt-0.5" />}
                      {isAnswered && isSelected && !isCorrect && (
                        <XCircle className="w-4 h-4 text-danger shrink-0 mt-0.5" />
                      )}
                    </button>
                  );
                })}
              </div>

              {/* Evaluation & Rebound Curve Simulation */}
              {isAnswered && simulationResult && (
                <motion.div
                  initial={{ opacity: 0, y: 15 }}
                  animate={{ opacity: 1, y: 0 }}
                  className="space-y-4 pt-2"
                >
                  {/* Feedback Explanation */}
                  <div
                    className={`p-4 rounded-xl border text-xs leading-relaxed ${
                      simulationResult.isCorrect
                        ? 'bg-success-subtle border-success/40 text-success'
                        : 'bg-danger-subtle border-danger/40 text-danger'
                    }`}
                  >
                    <div className="font-bold mb-1 flex items-center gap-1.5">
                      {simulationResult.isCorrect ? (
                        <>
                          <CheckCircle2 className="w-4 h-4" />
                          <span>Correct Invariant Verified! Memory Stabilized</span>
                        </>
                      ) : (
                        <>
                          <XCircle className="w-4 h-4" />
                          <span>Incorrect Invariant</span>
                        </>
                      )}
                    </div>
                    <p className="text-foreground-secondary">{simulationResult.explanation}</p>
                  </div>

                  {/* Interactive Ebbinghaus Curve Rebound Visualization */}
                  <div className="p-4 rounded-xl bg-surface/70 border border-border space-y-3">
                    <div className="flex items-center justify-between">
                      <h5 className="text-xs font-bold text-foreground uppercase tracking-wider flex items-center gap-1.5">
                        <TrendingUp className="w-4 h-4 text-success" />
                        Ebbinghaus Retention Curve Rebound
                      </h5>
                      <span className="text-[10px] font-mono font-semibold px-2 py-0.5 rounded bg-success-subtle text-success border border-success/30">
                        Half-Life: {simulationResult.oldHalfLifeDays}d →{' '}
                        {simulationResult.newHalfLifeDays}d (+225%)
                      </span>
                    </div>

                    {/* SVG Curve Chart */}
                    <div className="h-32 w-full bg-card rounded-lg p-2 border border-border relative overflow-hidden">
                      <svg className="w-full h-full" viewBox="0 0 300 100" preserveAspectRatio="none">
                        {/* Axes */}
                        <line x1="0" y1="95" x2="300" y2="95" stroke="var(--border-color)" strokeWidth="1" />
                        <line x1="10" y1="0" x2="10" y2="100" stroke="var(--border-color)" strokeWidth="1" />

                        {/* Old Decaying Curve (Red/Amber) */}
                        <path
                          d={curveData.reduce(
                            (acc, pt, i) =>
                              `${acc} ${i === 0 ? 'M' : 'L'} ${(pt.day / 30) * 280 + 10} ${
                                95 - pt.retentionOld * 85
                              }`,
                            ''
                          )}
                          fill="none"
                          stroke="#ef4444"
                          strokeWidth="2"
                          strokeDasharray="3 3"
                          opacity="0.6"
                        />

                        {/* Restored Rebound Curve (Emerald Green) */}
                        <motion.path
                          initial={{ pathLength: 0 }}
                          animate={{ pathLength: 1 }}
                          transition={{ duration: 1.2, ease: 'easeOut' }}
                          d={curveData.reduce(
                            (acc, pt, i) =>
                              `${acc} ${i === 0 ? 'M' : 'L'} ${(pt.day / 30) * 280 + 10} ${
                                95 - pt.retentionNew * 85
                              }`,
                            ''
                          )}
                          fill="none"
                          stroke="#10b981"
                          strokeWidth="2.5"
                        />
                      </svg>

                      {/* Chart Legend */}
                      <div className="absolute bottom-2 right-3 flex items-center gap-3 text-[10px] font-mono">
                        <span className="text-danger flex items-center gap-1">
                          <span className="w-2 h-0.5 bg-danger inline-block" /> Before Decay
                        </span>
                        <span className="text-success flex items-center gap-1">
                          <span className="w-2 h-0.5 bg-success inline-block" /> Restored
                        </span>
                      </div>
                    </div>

                    <div className="text-[11px] text-foreground-muted flex justify-between font-mono">
                      <span>Retention: {(simulationResult.restoredRetention * 100).toFixed(0)}%</span>
                      <span>
                        Next Recall:{' '}
                        {new Date(simulationResult.nextRecommendedRecallUtc).toLocaleDateString()}
                      </span>
                    </div>
                  </div>
                </motion.div>
              )}
            </div>

            {/* Drawer Footer */}
            <div className="p-4 border-t border-border bg-surface/50 flex justify-end">
              <button
                type="button"
                onClick={onClose}
                className="w-full py-2.5 px-4 rounded-xl bg-accent text-white font-medium text-xs hover:bg-accent-hover transition-colors shadow-subtle"
              >
                {isAnswered ? 'Complete & Resume Session' : 'Dismiss Quiz'}
              </button>
            </div>
          </motion.div>
        </div>
      )}
    </AnimatePresence>
  );
};
