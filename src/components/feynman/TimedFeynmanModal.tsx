/**
 * src/components/feynman/TimedFeynmanModal.tsx
 * ============================================
 * Production 4-Phase Accessible Modal for Explicit Timed-Reflection / Timed-Feynman Mode.
 *
 * Phases:
 * 1. CONFIG: Pre-flight duration (60s, 180s, 300s) & pedagogical mode selection
 * 2. ACTIVE: High-focus live countdown timer, hesitation telemetry tracking, LaTeX preview
 * 3. EVALUATION: Sub-second Proof of Teaching Insight (PoTI) breakdown & memory stability gain
 * 4. OFFLINE_PENDING: Optimistic local evaluation with background IndexedDB queueing
 */

import React, { useEffect, useCallback } from 'react';
import { useFeynmanStore } from '../../store/feynmanStore';
import { FeynmanDuration, FeynmanPromptType } from '../../types/feynman';
import { FeynmanCountdownTimer } from './FeynmanCountdownTimer';
import { FeynmanExplanationInput } from './FeynmanExplanationInput';
import { FeynmanFeedbackCard } from './FeynmanFeedbackCard';

export const TimedFeynmanModal: React.FC = () => {
  const [state, store] = useFeynmanStore();

  const {
    isOpen,
    phase,
    conceptName,
    bloomLevel,
    promptType,
    promptText,
    timeLimitSec,
    timeRemainingSec,
    isRunning,
    isPaused,
    explanationText,
    extensionUsed,
    canExtend,
    isSubmitting,
    evaluationResult,
    errorMessage
  } = state;

  // Handle ESC key to dismiss (with confirmation if actively typing)
  const handleKeyDown = useCallback(
    (e: KeyboardEvent) => {
      if (e.key === 'Escape' && isOpen) {
        if (phase === 'ACTIVE' && explanationText.trim().length > 30) {
          const confirmAbort = window.confirm(
            'Are you sure you want to exit your timed reflection? Your draft will be saved.'
          );
          if (confirmAbort) {
            store.closeSessionModal();
          }
        } else {
          store.closeSessionModal();
        }
      }
    },
    [isOpen, phase, explanationText, store]
  );

  useEffect(() => {
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [handleKeyDown]);

  if (!isOpen) return null;

  const durationOptions: { sec: FeynmanDuration; label: string; tag: string; desc: string }[] = [
    { sec: 60, label: '1 Minute', tag: '⚡ Express', desc: 'Core intuition & 1-sentence hook' },
    { sec: 180, label: '3 Minutes', tag: '🎯 Standard', desc: 'Complete explanation + real-world analogy' },
    { sec: 300, label: '5 Minutes', tag: '🔬 Deep Synthesis', desc: 'Step-by-step causal derivation & edge cases' }
  ];

  const promptOptions: { type: FeynmanPromptType; title: string; desc: string; icon: string }[] = [
    {
      type: 'ANALOGY_FOCUS',
      title: 'Real-World Analogy',
      desc: 'Ground the concept in a familiar everyday system without domain jargon.',
      icon: '🌉'
    },
    {
      type: 'ELI10',
      title: 'Teach a 10-Year-Old',
      desc: 'Explain with extreme clarity and simple vocabulary to test fundamental grasp.',
      icon: '🧒'
    },
    {
      type: 'MECHANISM_DERIVATION',
      title: 'Causal Derivation',
      desc: 'Derive the step-by-step mathematical or logical mechanics from first principles.',
      icon: '⚙️'
    },
    {
      type: 'DEEP_SYNTHESIS',
      title: 'Failure Mode Synthesis',
      desc: 'Explain what happens when this concept is omitted or incorrectly applied.',
      icon: '🔍'
    }
  ];

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center p-3 sm:p-6 bg-black/60 backdrop-blur-sm overflow-y-auto animate-fadeIn"
      role="dialog"
      aria-modal="true"
      aria-labelledby="feynman-modal-title"
    >
      <div className="relative w-full max-w-3xl rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-2xl overflow-hidden flex flex-col my-auto max-h-[92vh]">
        {/* Modal Top Header */}
        <div className="flex items-center justify-between px-6 py-4 border-b border-slate-200 dark:border-slate-800 bg-slate-50/70 dark:bg-slate-900/70">
          <div className="flex items-center gap-3">
            <div className="w-9 h-9 rounded-xl bg-violet-100 dark:bg-violet-900/50 text-violet-600 dark:text-violet-300 flex items-center justify-center text-lg font-bold">
              🧠
            </div>
            <div>
              <div className="flex items-center gap-2">
                <span className="text-[11px] font-bold uppercase tracking-wider text-violet-600 dark:text-violet-400">
                  Timed Feynman Protocol
                </span>
                <span className="px-1.5 py-0.2 rounded text-[10px] font-semibold bg-slate-200 dark:bg-slate-800 text-slate-700 dark:text-slate-300">
                  Bloom Lvl {bloomLevel}
                </span>
              </div>
              <h1 id="feynman-modal-title" className="text-base font-bold text-slate-900 dark:text-white leading-tight">
                {conceptName || 'Concept Reflection'}
              </h1>
            </div>
          </div>

          <button
            type="button"
            onClick={() => {
              if (phase === 'ACTIVE' && explanationText.trim().length > 30) {
                if (window.confirm('Cancel active reflection session? Your draft will be saved.')) {
                  store.closeSessionModal();
                }
              } else {
                store.closeSessionModal();
              }
            }}
            className="p-2 rounded-lg text-slate-400 hover:text-slate-600 dark:hover:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors"
            aria-label="Close dialog"
          >
            ✕
          </button>
        </div>

        {/* Modal Body */}
        <div className="p-6 overflow-y-auto flex-1">
          {/* Global Error Banner */}
          {errorMessage && (
            <div className="mb-4 p-3 rounded-xl bg-rose-50 dark:bg-rose-950/40 border border-rose-200 dark:border-rose-800 text-rose-800 dark:text-rose-300 text-xs flex items-center justify-between">
              <span>⚠️ {errorMessage}</span>
              <button
                type="button"
                onClick={() => store.setState({ errorMessage: null })}
                className="font-bold underline ml-2"
              >
                Dismiss
              </button>
            </div>
          )}

          {/* ==================================================== */}
          {/* PHASE 1: CONFIGURATION & PRE-FLIGHT                  */}
          {/* ==================================================== */}
          {phase === 'CONFIG' && (
            <div className="flex flex-col gap-6">
              <div>
                <h2 className="text-sm font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">
                  Step 1: Choose Your Time Envelope
                </h2>
                <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 mt-2.5">
                  {durationOptions.map((opt) => {
                    const isSelected = timeLimitSec === opt.sec;
                    return (
                      <button
                        key={opt.sec}
                        type="button"
                        onClick={() => store.setDurationLimit(opt.sec)}
                        className={`p-3.5 rounded-xl border text-left transition-all cursor-pointer ${
                          isSelected
                            ? 'border-violet-600 bg-violet-50/70 dark:bg-violet-950/40 dark:border-violet-500 ring-2 ring-violet-500/20 shadow-sm'
                            : 'border-slate-200 dark:border-slate-800 hover:border-slate-300 dark:hover:border-slate-700 bg-white dark:bg-slate-900'
                        }`}
                      >
                        <div className="flex items-center justify-between">
                          <span className="text-xs font-bold text-violet-600 dark:text-violet-400">{opt.tag}</span>
                          {isSelected && <span className="text-xs text-violet-600 font-bold">✓</span>}
                        </div>
                        <h3 className="text-base font-bold text-slate-900 dark:text-slate-100 mt-1">
                          {opt.label}
                        </h3>
                        <p className="text-xs text-slate-500 dark:text-slate-400 mt-0.5 leading-snug">
                          {opt.desc}
                        </p>
                      </button>
                    );
                  })}
                </div>
              </div>

              <div>
                <h2 className="text-sm font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">
                  Step 2: Select Reflection Strategy
                </h2>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 mt-2.5">
                  {promptOptions.map((opt) => {
                    const isSelected = promptType === opt.type;
                    return (
                      <button
                        key={opt.type}
                        type="button"
                        onClick={() => store.setPromptType(opt.type)}
                        className={`p-3.5 rounded-xl border text-left transition-all cursor-pointer ${
                          isSelected
                            ? 'border-violet-600 bg-violet-50/70 dark:bg-violet-950/40 dark:border-violet-500 ring-2 ring-violet-500/20 shadow-sm'
                            : 'border-slate-200 dark:border-slate-800 hover:border-slate-300 dark:hover:border-slate-700 bg-white dark:bg-slate-900'
                        }`}
                      >
                        <div className="flex items-center gap-2">
                          <span className="text-lg">{opt.icon}</span>
                          <h3 className="text-sm font-bold text-slate-900 dark:text-slate-100">
                            {opt.title}
                          </h3>
                        </div>
                        <p className="text-xs text-slate-500 dark:text-slate-400 mt-1 leading-snug">
                          {opt.desc}
                        </p>
                      </button>
                    );
                  })}
                </div>
              </div>

              {/* Start Session Action */}
              <div className="pt-2 flex items-center justify-end gap-3 border-t border-slate-100 dark:border-slate-800">
                <button
                  type="button"
                  onClick={store.closeSessionModal}
                  className="px-4 py-2.5 rounded-xl border border-slate-300 dark:border-slate-700 text-sm font-semibold text-slate-700 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors"
                >
                  Cancel
                </button>
                <button
                  type="button"
                  disabled={isSubmitting}
                  onClick={() => store.startSession()}
                  className="px-6 py-2.5 rounded-xl bg-violet-600 hover:bg-violet-700 active:scale-98 text-white text-sm font-bold shadow-lg shadow-violet-500/25 transition-all flex items-center gap-2 cursor-pointer disabled:opacity-50"
                >
                  {isSubmitting ? (
                    <>
                      <span className="animate-spin">⏳</span>
                      <span>Initializing...</span>
                    </>
                  ) : (
                    <>
                      <span>⚡</span>
                      <span>Begin Timed Reflection ({Math.round(timeLimitSec / 60)}m)</span>
                    </>
                  )}
                </button>
              </div>
            </div>
          )}

          {/* ==================================================== */}
          {/* PHASE 2: ACTIVE LIVE COUNTDOWN & INPUT               */}
          {/* ==================================================== */}
          {phase === 'ACTIVE' && (
            <div className="flex flex-col gap-5">
              {/* Circular Countdown Progress Widget */}
              <FeynmanCountdownTimer
                timeRemainingSec={timeRemainingSec}
                timeLimitSec={timeLimitSec}
                isRunning={isRunning}
                isPaused={isPaused}
                extensionUsed={extensionUsed}
                canExtend={canExtend}
                onApplyExtension={store.applyExtension}
                onPauseToggle={() => (isPaused ? store.resumeTimer() : store.pauseTimer())}
              />

              {/* Explanation Input Area */}
              <FeynmanExplanationInput
                value={explanationText}
                onChange={store.updateExplanation}
                onKeyDownRecord={store.recordKeystroke}
                onSubmitShortcut={() => store.submitSession()}
                promptText={promptText}
                conceptName={conceptName}
                disabled={isSubmitting}
              />

              {/* Action Toolbar */}
              <div className="flex items-center justify-between pt-2 border-t border-slate-100 dark:border-slate-800">
                <button
                  type="button"
                  onClick={() => {
                    if (window.confirm('Cancel active reflection? Your text will remain saved as a local draft.')) {
                      store.closeSessionModal();
                    }
                  }}
                  className="px-3.5 py-2 rounded-xl text-xs font-semibold text-slate-500 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors"
                >
                  Cancel Reflection
                </button>

                <button
                  type="button"
                  disabled={isSubmitting || explanationText.trim().length < 10}
                  onClick={() => store.submitSession()}
                  className={`px-6 py-2.5 rounded-xl text-sm font-bold text-white shadow-lg transition-all flex items-center gap-2 ${
                    explanationText.trim().length >= 10 && !isSubmitting
                      ? 'bg-violet-600 hover:bg-violet-700 active:scale-98 shadow-violet-500/25 cursor-pointer'
                      : 'bg-slate-300 dark:bg-slate-800 text-slate-500 cursor-not-allowed shadow-none'
                  }`}
                >
                  {isSubmitting ? (
                    <>
                      <span className="animate-spin">⏳</span>
                      <span>Evaluating PoTI...</span>
                    </>
                  ) : (
                    <>
                      <span>🚀</span>
                      <span>Submit Explanation</span>
                    </>
                  )}
                </button>
              </div>
            </div>
          )}

          {/* ==================================================== */}
          {/* PHASE 3 & 4: EVALUATION & OFFLINE PENDING FEEDBACK   */}
          {/* ==================================================== */}
          {(phase === 'EVALUATION' || phase === 'OFFLINE_PENDING') && evaluationResult && (
            <FeynmanFeedbackCard
              evaluation={evaluationResult}
              conceptName={conceptName}
              onClose={store.closeSessionModal}
              onRetry={store.retrySession}
            />
          )}

          {/* ERROR PHASE */}
          {phase === 'ERROR' && (
            <div className="p-8 text-center flex flex-col items-center gap-4">
              <span className="text-4xl">⚠️</span>
              <h2 className="text-lg font-bold text-slate-900 dark:text-white">
                Reflection Submission Error
              </h2>
              <p className="text-sm text-slate-500 max-w-md">
                {errorMessage || 'An error occurred while evaluating your explanation.'}
              </p>
              <div className="flex items-center gap-3 mt-2">
                <button
                  type="button"
                  onClick={store.closeSessionModal}
                  className="px-4 py-2 rounded-xl border border-slate-300 dark:border-slate-700 text-sm font-semibold"
                >
                  Close
                </button>
                <button
                  type="button"
                  onClick={() => store.submitSession()}
                  className="px-5 py-2 rounded-xl bg-violet-600 text-white text-sm font-bold"
                >
                  Retry Submission
                </button>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
