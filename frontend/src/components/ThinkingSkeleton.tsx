'use client';

import React from 'react';
import { motion } from 'framer-motion';
import { Brain, Cpu, Sparkles } from 'lucide-react';

interface ThinkingSkeletonProps {
  stage?: 'EPISTEMIC_BOUNDS' | 'DEFLECTION_DAG' | 'CAUSAL_VERIFICATION';
}

const STAGE_LABELS: Record<string, { label: string; icon: React.ComponentType<{ className?: string }> }> = {
  EPISTEMIC_BOUNDS: {
    label: 'Evaluating epistemic bounds & anti-sycophancy constraints...',
    icon: Brain,
  },
  DEFLECTION_DAG: {
    label: 'Checking Socratic Deflection DAG & prerequisite traversal...',
    icon: Cpu,
  },
  CAUSAL_VERIFICATION: {
    label: 'Running CAS symbolic verification & Lean 4 invariant checks...',
    icon: Sparkles,
  },
};

export const ThinkingSkeleton: React.FC<ThinkingSkeletonProps> = ({
  stage = 'EPISTEMIC_BOUNDS',
}) => {
  const current = STAGE_LABELS[stage] || STAGE_LABELS.EPISTEMIC_BOUNDS;
  const IconComponent = current.icon;

  return (
    <motion.div
      initial={{ opacity: 0, y: 8, scale: 0.98 }}
      animate={{ opacity: 1, y: 0, scale: 1 }}
      exit={{ opacity: 0, y: -6, scale: 0.98 }}
      transition={{ duration: 0.25, ease: 'easeOut' }}
      className="p-4 rounded-2xl border border-accent/20 bg-card/60 glass-card space-y-3 max-w-2xl"
    >
      {/* Animated Header Badge */}
      <div className="flex items-center gap-2 text-xs font-medium text-accent">
        <motion.div
          animate={{ rotate: [0, 360] }}
          transition={{ duration: 4, repeat: Infinity, ease: 'linear' }}
        >
          <IconComponent className="w-4 h-4 text-accent" />
        </motion.div>
        <span className="font-mono tracking-wide">{current.label}</span>
      </div>

      {/* Shimmer skeleton lines */}
      <div className="space-y-2.5 pt-1">
        <div className="relative overflow-hidden h-3.5 bg-surface/80 rounded-full w-11/12">
          <motion.div
            className="absolute inset-0 -translate-x-full bg-gradient-to-r from-transparent via-accent/20 to-transparent"
            animate={{ translateX: ['-100%', '200%'] }}
            transition={{ duration: 1.6, repeat: Infinity, ease: 'easeInOut' }}
          />
        </div>
        <div className="relative overflow-hidden h-3.5 bg-surface/80 rounded-full w-3/4">
          <motion.div
            className="absolute inset-0 -translate-x-full bg-gradient-to-r from-transparent via-accent/20 to-transparent"
            animate={{ translateX: ['-100%', '200%'] }}
            transition={{ duration: 1.6, repeat: Infinity, ease: 'easeInOut', delay: 0.2 }}
          />
        </div>
        <div className="relative overflow-hidden h-3.5 bg-surface/80 rounded-full w-5/6">
          <motion.div
            className="absolute inset-0 -translate-x-full bg-gradient-to-r from-transparent via-accent/20 to-transparent"
            animate={{ translateX: ['-100%', '200%'] }}
            transition={{ duration: 1.6, repeat: Infinity, ease: 'easeInOut', delay: 0.4 }}
          />
        </div>
      </div>
    </motion.div>
  );
};
