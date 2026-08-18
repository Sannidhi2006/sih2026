'use client';

import React, { useState } from 'react';
import Link from 'next/link';
import { Layers, Award, Sparkles, Brain, Clock, ShieldCheck, Activity } from 'lucide-react';
import { SkillGraph } from '../../components/SkillGraph';
import { FeynmanModeModal } from '../../components/FeynmanModeModal';
import { usePopQuiz } from '../../context/PopQuizContext';
import { MOCK_SKILL_NODES } from '../../data/mockSkillGraph';

export default function GraphPage() {
  const { openPopQuiz } = usePopQuiz();
  const [feynmanTarget, setFeynmanTarget] = useState<{ id: string; title: string } | null>(null);

  const demonstratedCount = MOCK_SKILL_NODES.filter(
    (n) => n.state === 'DEMONSTRATED_COMPETENCE'
  ).length;
  const decayCount = MOCK_SKILL_NODES.filter((n) => n.state === 'DECAY_WARNING').length;

  return (
    <div className="space-y-6 pb-8">
      {/* Header Banner */}
      <div className="flex flex-wrap items-center justify-between gap-4 p-5 rounded-2xl bg-card border border-border glass-card">
        <div>
          <div className="flex items-center gap-2">
            <h1 className="text-xl sm:text-2xl font-bold text-foreground">
              Capability Graph
            </h1>
            <span className="text-xs font-mono font-semibold px-2 py-0.5 rounded-full bg-accent-subtle text-accent border border-accent/20">
              {MOCK_SKILL_NODES.length} Connected Nodes
            </span>
          </div>
          <p className="text-xs text-foreground-secondary mt-1">
            A visual map of your verified skills and learning progress.
          </p>
        </div>

        {/* Global Graph Stats */}
        <div className="flex items-center gap-3">
          <div className="flex items-center gap-2 px-3 py-1.5 rounded-xl bg-success-subtle text-success border border-success/30 font-mono text-xs font-semibold">
            <Award className="w-4 h-4" />
            <span>{demonstratedCount} Demonstrated</span>
          </div>

          {decayCount > 0 && (
            <button
              type="button"
              onClick={() => openPopQuiz()}
              className="flex items-center gap-2 px-3 py-1.5 rounded-xl bg-warning-subtle text-warning border border-warning/30 hover:bg-warning/20 font-mono text-xs font-semibold transition-colors"
            >
              <Clock className="w-4 h-4 animate-pulse" />
              <span>{decayCount} Decay Alert</span>
            </button>
          )}
        </div>
      </div>

      {/* Interactive Graph Component */}
      <SkillGraph
        onLaunchFeynman={(id, title) => setFeynmanTarget({ id, title })}
        onTriggerDecayQuiz={() => openPopQuiz()}
      />



      {/* Feynman Mode Modal */}
      {feynmanTarget && (
        <FeynmanModeModal
          isOpen={Boolean(feynmanTarget)}
          conceptId={feynmanTarget.id}
          conceptName={feynmanTarget.title}
          onClose={() => setFeynmanTarget(null)}
        />
      )}
    </div>
  );
}
