/**
 * src/components/feynman/FeynmanFeedbackCard.tsx
 * ==============================================
 * Proof of Teaching Insight (PoTI) Evaluation & Memory Stability Gain Visualizer.
 *
 * Features:
 * - Overall PoTI score gauge with competence gate indicator (>= 0.85 demonstrated competence threshold)
 * - 4-dimension score breakdown: Clarity (30%), Simplicity (25%), Analogy (25%), Resolution (20%)
 * - Dynamic memory retention M(t) restoration & half-life stability gain (+Delta S days)
 * - Qualitative diagnostic feedback (Strengths & Gaps)
 * - Offline sync status notice when optimistic evaluation is active
 */

import React, { useMemo } from 'react';
import { SubmitFeynmanResponse } from '../../types/feynman';

interface FeynmanFeedbackCardProps {
  evaluation: SubmitFeynmanResponse;
  conceptName: string | null;
  onClose: () => void;
  onRetry: () => void;
}

export const FeynmanFeedbackCard: React.FC<FeynmanFeedbackCardProps> = ({
  evaluation,
  conceptName,
  onClose,
  onRetry
}) => {
  const { poti_score, breakdown, strengths, conceptual_gaps, retention_delta, is_optimistic_offline } = evaluation;

  // Grade classification
  const gradeMeta = useMemo(() => {
    if (poti_score >= 0.85) {
      return {
        label: 'Demonstrated Competence (PoTI ≥ 0.85)',
        badge: 'bg-emerald-500 text-white',
        banner: 'bg-emerald-50 text-emerald-900 border-emerald-200 dark:bg-emerald-950/40 dark:text-emerald-200 dark:border-emerald-800',
        ring: 'text-emerald-500',
        icon: '🏆'
      };
    }
    if (poti_score >= 0.65) {
      return {
        label: 'Solid Insight (PoTI ≥ 0.65)',
        badge: 'bg-blue-500 text-white',
        banner: 'bg-blue-50 text-blue-900 border-blue-200 dark:bg-blue-950/40 dark:text-blue-200 dark:border-blue-800',
        ring: 'text-blue-500',
        icon: '✨'
      };
    }
    if (poti_score >= 0.50) {
      return {
        label: 'Developing Understanding',
        badge: 'bg-amber-500 text-white',
        banner: 'bg-amber-50 text-amber-900 border-amber-200 dark:bg-amber-950/40 dark:text-amber-200 dark:border-amber-800',
        ring: 'text-amber-500',
        icon: '🌱'
      };
    }
    return {
      label: 'Needs Deepening',
      badge: 'bg-rose-500 text-white',
      banner: 'bg-rose-50 text-rose-900 border-rose-200 dark:bg-rose-950/40 dark:text-rose-200 dark:border-rose-800',
      ring: 'text-rose-500',
      icon: '🔄'
    };
  }, [poti_score]);

  // Dimension details
  const criteria = [
    {
      name: 'Diagnostic Clarity (30%)',
      score: breakdown.diagnostic_clarity,
      description: 'Logical soundness and coherent progression of thought.'
    },
    {
      name: 'Conceptual Simplicity (25%)',
      score: breakdown.conceptual_simplicity,
      description: 'Plain language avoiding circular jargon or technical buzzwords.'
    },
    {
      name: 'Analogy Accuracy (25%)',
      score: breakdown.analogy_accuracy,
      description: 'Grounded real-world metaphors that mirror underlying structures.'
    },
    {
      name: 'Resolution & Mechanics (20%)',
      score: breakdown.resolution,
      description: 'Coverage of fundamental cause-and-effect mechanisms.'
    }
  ];

  return (
    <div className="flex flex-col gap-6 text-slate-800 dark:text-slate-100">
      {/* Offline Alert Banner if applicable */}
      {is_optimistic_offline && (
        <div className="p-3 rounded-xl bg-amber-50 dark:bg-amber-950/40 border border-amber-300 dark:border-amber-700 text-amber-800 dark:text-amber-300 text-xs flex items-center gap-2">
          <span>📡</span>
          <span>
            <strong>Offline Mode Active:</strong> Evaluated using local heuristics. Full AI PoTI evaluation and blockchain attestation will sync when back online.
          </span>
        </div>
      )}

      {/* Header Score Hero Card */}
      <div className={`p-6 rounded-2xl border ${gradeMeta.banner} flex flex-col md:flex-row items-center justify-between gap-6 shadow-sm`}>
        <div className="flex items-center gap-4">
          <div className="w-16 h-16 rounded-2xl bg-white/80 dark:bg-slate-900/80 shadow-sm border border-black/5 dark:border-white/10 flex items-center justify-center text-3xl">
            {gradeMeta.icon}
          </div>
          <div>
            <div className="flex items-center gap-2">
              <span className={`px-2.5 py-0.5 rounded-full text-xs font-bold ${gradeMeta.badge}`}>
                {gradeMeta.label}
              </span>
              {poti_score >= 0.85 && (
                <span className="text-xs font-semibold text-emerald-700 dark:text-emerald-300 flex items-center gap-1">
                  <span>🛡️</span> zk-Proof Ready
                </span>
              )}
            </div>
            <h2 className="text-xl font-bold mt-1 text-slate-900 dark:text-white">
              {conceptName || 'Concept'} Reflection Insights
            </h2>
            <p className="text-xs opacity-80 mt-0.5">
              Evaluated under the Socratic Proof of Teaching Insight (PoTI) protocol.
            </p>
          </div>
        </div>

        {/* Big PoTI Score Badge */}
        <div className="flex flex-col items-center justify-center p-3.5 px-6 rounded-xl bg-white/90 dark:bg-slate-900/90 border border-black/5 dark:border-white/10 text-center min-w-[140px] shadow-sm">
          <span className="text-xs font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">
            Overall PoTI
          </span>
          <span className="text-3xl font-extrabold font-mono text-violet-600 dark:text-violet-400 mt-0.5">
            {(poti_score * 100).toFixed(0)}%
          </span>
          <span className="text-[11px] font-medium text-slate-500 dark:text-slate-400">
            Score: {poti_score.toFixed(3)} / 1.000
          </span>
        </div>
      </div>

      {/* Memory Retention & Stability Delta Panel */}
      <div className="p-4 rounded-xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-sm grid grid-cols-1 sm:grid-cols-2 gap-4">
        {/* Retention M(t) Restore */}
        <div className="flex items-center gap-3 p-3 rounded-lg bg-slate-50 dark:bg-slate-800/50">
          <span className="text-2xl">📈</span>
          <div>
            <span className="text-xs font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">
              Active Retention M(t)
            </span>
            <div className="flex items-center gap-2 mt-0.5">
              <span className="text-sm font-medium line-through text-slate-400">
                {(retention_delta.previous_retention * 100).toFixed(0)}%
              </span>
              <span className="text-xs font-bold text-slate-400">→</span>
              <span className="text-base font-bold text-emerald-600 dark:text-emerald-400">
                {(retention_delta.updated_retention * 100).toFixed(0)}%
              </span>
              <span className="text-xs font-semibold text-emerald-600 dark:text-emerald-400 bg-emerald-50 dark:bg-emerald-950/60 px-1.5 py-0.5 rounded">
                +{( (retention_delta.updated_retention - retention_delta.previous_retention) * 100 ).toFixed(0)}% Boost
              </span>
            </div>
          </div>
        </div>

        {/* Half-Life Stability Gain S */}
        <div className="flex items-center gap-3 p-3 rounded-lg bg-slate-50 dark:bg-slate-800/50">
          <span className="text-2xl">⏳</span>
          <div>
            <span className="text-xs font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">
              Memory Half-Life (Stability S)
            </span>
            <div className="flex items-center gap-2 mt-0.5">
              <span className="text-sm font-medium text-slate-600 dark:text-slate-300">
                {retention_delta.previous_stability_days.toFixed(1)}d
              </span>
              <span className="text-xs font-bold text-slate-400">→</span>
              <span className="text-base font-bold text-violet-600 dark:text-violet-400">
                {retention_delta.updated_stability_days.toFixed(1)} days
              </span>
              <span className="text-xs font-semibold text-violet-600 dark:text-violet-400 bg-violet-50 dark:bg-violet-950/60 px-1.5 py-0.5 rounded">
                +{retention_delta.stability_gain_days.toFixed(2)}d
              </span>
            </div>
          </div>
        </div>
      </div>

      {/* 4-Dimension Rubric Breakdown Progress Bars */}
      <div className="p-5 rounded-xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 shadow-sm flex flex-col gap-4">
        <h3 className="text-sm font-bold uppercase tracking-wider text-slate-700 dark:text-slate-300 flex items-center gap-2">
          <span>📊</span> Proof of Teaching Rubric Breakdown
        </h3>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {criteria.map((item, idx) => {
            const pct = Math.round(item.score * 100);
            return (
              <div key={idx} className="flex flex-col gap-1.5 p-3 rounded-lg bg-slate-50/70 dark:bg-slate-800/40">
                <div className="flex items-center justify-between text-xs">
                  <span className="font-semibold text-slate-800 dark:text-slate-200">{item.name}</span>
                  <span className="font-mono font-bold text-slate-700 dark:text-slate-300">{pct}%</span>
                </div>
                {/* Progress bar */}
                <div className="w-full h-2 rounded-full bg-slate-200 dark:bg-slate-700 overflow-hidden">
                  <div
                    className={`h-full rounded-full transition-all duration-700 ${
                      pct >= 80 ? 'bg-emerald-500' : pct >= 60 ? 'bg-violet-500' : pct >= 40 ? 'bg-amber-500' : 'bg-rose-500'
                    }`}
                    style={{ width: `${pct}%` }}
                  />
                </div>
                <p className="text-[11px] text-slate-500 dark:text-slate-400 leading-tight">
                  {item.description}
                </p>
              </div>
            );
          })}
        </div>
      </div>

      {/* Qualitative Feedback: Strengths & Gaps */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {/* Strengths */}
        <div className="p-4 rounded-xl border border-emerald-200/80 dark:border-emerald-800/60 bg-emerald-50/40 dark:bg-emerald-950/20 flex flex-col gap-2">
          <h4 className="text-xs font-bold uppercase tracking-wider text-emerald-800 dark:text-emerald-300 flex items-center gap-1.5">
            <span>✅</span> Conceptual Strengths
          </h4>
          {strengths.length > 0 ? (
            <ul className="text-xs text-emerald-900 dark:text-emerald-200 space-y-1.5 pl-4 list-disc">
              {strengths.map((s, idx) => (
                <li key={idx}>{s}</li>
              ))}
            </ul>
          ) : (
            <p className="text-xs text-slate-500 italic">No specific strengths identified.</p>
          )}
        </div>

        {/* Gaps */}
        <div className="p-4 rounded-xl border border-amber-200/80 dark:border-amber-800/60 bg-amber-50/40 dark:bg-amber-950/20 flex flex-col gap-2">
          <h4 className="text-xs font-bold uppercase tracking-wider text-amber-800 dark:text-amber-300 flex items-center gap-1.5">
            <span>🔍</span> Areas to Sharpen
          </h4>
          {conceptual_gaps.length > 0 ? (
            <ul className="text-xs text-amber-900 dark:text-amber-200 space-y-1.5 pl-4 list-disc">
              {conceptual_gaps.map((g, idx) => (
                <li key={idx}>{g}</li>
              ))}
            </ul>
          ) : (
            <p className="text-xs text-emerald-700 dark:text-emerald-300 font-medium">
              No significant conceptual gaps found! Great job.
            </p>
          )}
        </div>
      </div>

      {/* Footer Controls */}
      <div className="flex items-center justify-end gap-3 pt-2">
        <button
          type="button"
          onClick={onRetry}
          className="px-4 py-2.5 rounded-xl border border-slate-300 dark:border-slate-700 text-sm font-semibold text-slate-700 dark:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors cursor-pointer"
        >
          Try Another Reflection
        </button>
        <button
          type="button"
          onClick={onClose}
          className="px-5 py-2.5 rounded-xl bg-violet-600 hover:bg-violet-700 text-white text-sm font-semibold shadow-md shadow-violet-500/20 transition-all cursor-pointer"
        >
          Return to Dashboard
        </button>
      </div>
    </div>
  );
};
