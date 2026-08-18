'use client';

import * as React from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { X, Brain, Zap, CheckCircle2, AlertTriangle, ArrowRight, RotateCcw, ShieldCheck } from 'lucide-react';
import { mockDecayQuizItems } from '@/data/mockData';
import { DecayQuizItem } from '@/types';
import { cn } from '@/lib/utils';

export interface DecayPopQuizDrawerProps {
  isOpen: boolean;
  onClose: () => void;
  onSuccessRebound?: (reboundDelta: number) => void;
}

export function DecayPopQuizDrawer({
  isOpen,
  onClose,
  onSuccessRebound,
}: DecayPopQuizDrawerProps) {
  const [currentIndex, setCurrentIndex] = React.useState(0);
  const [selectedOption, setSelectedOption] = React.useState<number | null>(null);
  const [isAnswered, setIsAnswered] = React.useState(false);
  const [reboundedScore, setReboundedScore] = React.useState(0.42);

  const quiz: DecayQuizItem = mockDecayQuizItems[currentIndex] || mockDecayQuizItems[0];
  const isCorrect = selectedOption === quiz.correctIndex;

  const handleSelect = (idx: number) => {
    if (isAnswered) return;
    setSelectedOption(idx);
    setIsAnswered(true);

    if (idx === quiz.correctIndex) {
      const newScore = Math.min(1.0, reboundedScore + quiz.decayReboundDelta);
      setReboundedScore(newScore);
      onSuccessRebound?.(quiz.decayReboundDelta);

      // Trigger celebration if canvas-confetti is available in client
      try {
        import('canvas-confetti').then((confettiModule) => {
          const confetti = confettiModule.default || confettiModule;
          confetti({
            particleCount: 50,
            spread: 60,
            origin: { y: 0.6, x: 0.8 },
          });
        }).catch(() => {
          // ignore if SSR or unavailable
        });
      } catch {
        // ignore
      }
    }
  };

  const handleNext = () => {
    setSelectedOption(null);
    setIsAnswered(false);
    setCurrentIndex((prev) => (prev + 1) % mockDecayQuizItems.length);
  };

  const handleReset = () => {
    setSelectedOption(null);
    setIsAnswered(false);
  };

  return (
    <AnimatePresence>
      {isOpen && (
        <>
          {/* Backdrop Blur Overlay */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            onClick={onClose}
            className="fixed inset-0 z-50 bg-black/60 backdrop-blur-sm"
          />

          {/* Slide-over Drawer Panel */}
          <motion.div
            initial={{ x: '100%' }}
            animate={{ x: 0 }}
            exit={{ x: '100%' }}
            transition={{ type: 'spring', damping: 26, stiffness: 280, mass: 0.9 }}
            className="fixed inset-y-0 right-0 z-50 w-full max-w-lg bg-card border-l border-border shadow-2xl flex flex-col overflow-hidden"
          >
            {/* Header */}
            <div className="p-5 border-b border-border flex items-center justify-between bg-surface/50">
              <div className="flex items-center gap-3">
                <div className="w-10 h-10 rounded-xl bg-warning/15 text-warning flex items-center justify-center border border-warning/30">
                  <Brain className="w-5 h-5 animate-pulse" />
                </div>
                <div>
                  <div className="flex items-center gap-2">
                    <h2 className="text-base font-bold text-foreground">
                      Active Recall Recalibration
                    </h2>
                    <span className="px-2 py-0.5 rounded-full text-[10px] font-bold bg-warning/20 text-warning border border-warning/30">
                      Decay Alert
                    </span>
                  </div>
                  <p className="text-xs text-foreground-muted">
                    Ebbinghaus retention threshold drop detected
                  </p>
                </div>
              </div>

              <button
                onClick={onClose}
                className="p-1.5 rounded-lg text-foreground-muted hover:text-foreground hover:bg-surface transition-colors"
                aria-label="Close Drawer"
              >
                <X className="w-5 h-5" />
              </button>
            </div>

            {/* Retention Live Gauge */}
            <div className="px-6 py-4 bg-surface/30 border-b border-border-subtle flex items-center justify-between">
              <div className="space-y-1">
                <div className="text-xs font-semibold text-foreground-secondary">
                  Target Capability:
                </div>
                <div className="text-sm font-bold text-accent">
                  {quiz.capabilityLabel || 'Parametric Ebbinghaus Retention'}
                </div>
              </div>
              <div className="text-right">
                <div className="text-[11px] text-foreground-muted">Retention Level</div>
                <div className="flex items-center gap-1.5 text-base font-mono font-bold">
                  <span className={cn(reboundedScore >= 0.7 ? 'text-success' : 'text-warning')}>
                    {(reboundedScore * 100).toFixed(0)}%
                  </span>
                  {isAnswered && isCorrect && (
                    <span className="text-xs font-bold text-success animate-bounce">
                      (+{(quiz.decayReboundDelta * 100).toFixed(0)}%)
                    </span>
                  )}
                </div>
              </div>
            </div>

            {/* Content Area */}
            <div className="flex-1 overflow-y-auto p-6 space-y-6">
              {/* Question Box */}
              <div className="space-y-3">
                <div className="flex items-center justify-between text-xs text-foreground-muted">
                  <span className="font-semibold uppercase tracking-wider">
                    Question {currentIndex + 1} of {mockDecayQuizItems.length}
                  </span>
                  <span className="px-2 py-0.5 rounded bg-surface border border-border text-[11px]">
                    {quiz.difficulty || 'Intermediate'}
                  </span>
                </div>
                <div className="text-sm font-medium text-foreground leading-relaxed p-4 rounded-xl bg-surface/60 border border-border">
                  {quiz.prompt}
                </div>
              </div>

              {/* Options */}
              <div className="space-y-2.5">
                {quiz.options.map((option, idx) => {
                  const isSelected = selectedOption === idx;
                  const isThisCorrect = idx === quiz.correctIndex;
                  let optionStyle =
                    'border-border hover:border-accent/40 bg-card hover:bg-surface text-foreground';

                  if (isAnswered) {
                    if (isThisCorrect) {
                      optionStyle =
                        'border-success bg-success-subtle text-success-text font-semibold ring-1 ring-success';
                    } else if (isSelected && !isCorrect) {
                      optionStyle =
                        'border-danger bg-danger-subtle text-danger-text ring-1 ring-danger';
                    } else {
                      optionStyle = 'opacity-50 border-border bg-surface text-foreground-muted';
                    }
                  }

                  return (
                    <button
                      key={idx}
                      disabled={isAnswered}
                      onClick={() => handleSelect(idx)}
                      className={cn(
                        'w-full text-left p-3.5 rounded-xl border text-xs leading-relaxed transition-all flex items-start gap-3',
                        optionStyle
                      )}
                    >
                      <span className="w-5 h-5 rounded-full border border-current flex-shrink-0 flex items-center justify-center font-bold text-[10px] mt-0.5">
                        {String.fromCharCode(65 + idx)}
                      </span>
                      <span className="flex-1">{option}</span>
                      {isAnswered && isThisCorrect && (
                        <CheckCircle2 className="w-4 h-4 text-success flex-shrink-0 mt-0.5" />
                      )}
                      {isAnswered && isSelected && !isCorrect && (
                        <AlertTriangle className="w-4 h-4 text-danger flex-shrink-0 mt-0.5" />
                      )}
                    </button>
                  );
                })}
              </div>

              {/* Explanation Card */}
              <AnimatePresence>
                {isAnswered && (
                  <motion.div
                    initial={{ opacity: 0, y: 10 }}
                    animate={{ opacity: 1, y: 0 }}
                    className={cn(
                      'p-4 rounded-xl border space-y-2',
                      isCorrect
                        ? 'bg-success/10 border-success/30 text-foreground'
                        : 'bg-warning/10 border-warning/30 text-foreground'
                    )}
                  >
                    <div className="flex items-center gap-2 text-xs font-bold">
                      {isCorrect ? (
                        <>
                          <Zap className="w-4 h-4 text-success" />
                          <span className="text-success">
                            Recalibration Successful! +{(quiz.decayReboundDelta * 100).toFixed(0)}% Stability Boost
                          </span>
                        </>
                      ) : (
                        <>
                          <RotateCcw className="w-4 h-4 text-warning" />
                          <span className="text-warning">
                            Incorrect. Reviewing First Principles:
                          </span>
                        </>
                      )}
                    </div>
                    <p className="text-xs leading-relaxed text-foreground-secondary">
                      {quiz.explanation}
                    </p>
                  </motion.div>
                )}
              </AnimatePresence>
            </div>

            {/* Footer Actions */}
            <div className="p-4 border-t border-border bg-surface/50 flex items-center justify-between">
              <div className="flex items-center gap-1.5 text-[11px] text-foreground-muted">
                <ShieldCheck className="w-3.5 h-3.5 text-accent" />
                <span>Stwo M31 STARK attested recall event</span>
              </div>

              <div className="flex items-center gap-2">
                {isAnswered ? (
                  <button
                    onClick={handleNext}
                    className="flex items-center gap-1.5 px-4 py-2 rounded-lg bg-accent text-white font-medium text-xs hover:bg-accent-hover transition-colors shadow-sm"
                  >
                    <span>Next Recall Item</span>
                    <ArrowRight className="w-3.5 h-3.5" />
                  </button>
                ) : (
                  <button
                    onClick={handleReset}
                    className="px-3 py-2 rounded-lg border border-border text-xs text-foreground-muted hover:text-foreground hover:bg-surface transition-colors"
                  >
                    Clear
                  </button>
                )}
              </div>
            </div>
          </motion.div>
        </>
      )}
    </AnimatePresence>
  );
}

export default DecayPopQuizDrawer;
