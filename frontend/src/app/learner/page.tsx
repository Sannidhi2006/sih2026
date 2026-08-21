'use client';

import React, { useState } from 'react';
import Link from 'next/link';
import { Brain, Layers, ShieldCheck, Zap, Sparkles } from 'lucide-react';
import { SocraticChat } from '../../components/SocraticChat';
import { usePopQuiz } from '../../context/PopQuizContext';

export default function LearnerPage() {
  const { openPopQuiz } = usePopQuiz();
  const [isConstraintsOpen, setIsConstraintsOpen] = useState(false);

  return (
    <div className="space-y-6 pb-8">


      {/* Socratic Chat Container */}
      <div className="w-full">
        <SocraticChat />
      </div>

      {/* Constraints Toggle Button */}
      <button 
        onClick={() => setIsConstraintsOpen(true)}
        className="fixed top-1/2 right-0 -translate-y-1/2 z-40 bg-card border border-border border-r-0 rounded-l-xl p-2.5 shadow-card hover:bg-card-hover transition-colors"
        title="View Dialectic Constraints"
      >
        <ShieldCheck className="w-5 h-5 text-success" />
      </button>

      {/* Constraints Slide-out Panel */}
      {isConstraintsOpen && (
        <div className="fixed inset-y-0 right-0 w-80 bg-card border-l border-border shadow-2xl z-50 p-6 flex flex-col animate-in slide-in-from-right duration-300">
          <div className="flex items-center justify-between mb-6">
            <h3 className="font-bold text-xs text-foreground uppercase tracking-wider flex items-center gap-2">
              <ShieldCheck className="w-4 h-4 text-success" />
              Dialectic Constraints
            </h3>
            <button 
              onClick={() => setIsConstraintsOpen(false)}
              className="p-1.5 rounded-lg hover:bg-surface text-foreground-muted hover:text-foreground transition-colors"
            >
              ✕
            </button>
          </div>
          <div className="space-y-4 text-sm text-foreground-secondary leading-relaxed">
            <p>
              • <strong className="text-foreground">Non-Sycophancy Invariant</strong>: Tutor rejects
              flattery and forces structural justification.
            </p>
            <p>
              • <strong className="text-foreground">CAS Symbolic Oracles</strong>: Lean 4 theorem
              prover & SymPy verify all algebra.
            </p>
            <p>
              • <strong className="text-foreground">Cognitive Friction</strong>: Maintains optimal
              learning challenge.
            </p>
          </div>
        </div>
      )}
    </div>
  );
}
