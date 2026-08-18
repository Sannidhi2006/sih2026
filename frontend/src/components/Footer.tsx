'use client';

import React from 'react';
import { ShieldCheck, Cpu, Lock, Sparkles, BookOpen } from 'lucide-react';

export const Footer: React.FC = () => {
  return (
    <footer className="w-full border-t border-border/80 bg-surface/40 py-8 text-xs text-foreground-secondary mt-auto">
      <div className="w-full px-4 sm:px-6 lg:px-8 flex flex-col sm:flex-row items-center justify-between gap-4">
        {/* Left: Platform Identity */}
        <div className="flex flex-col items-center sm:items-start gap-1">
          <div className="flex items-center gap-2 font-semibold text-foreground">
            <ShieldCheck className="w-4 h-4 text-accent" />
            <span>Smitrace Self-Sovereign Socratic Engine</span>
          </div>
          <p className="text-[11px] text-foreground-muted">
            Living Evidence Graph of Human Capability • Demonstrated Competence Paradigm
          </p>
        </div>

        {/* Center/Right: Trust Badges */}
        <div className="flex flex-wrap items-center justify-center gap-3 text-[11px] font-medium text-foreground-muted">
          <span className="flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-card border border-border">
            <ShieldCheck className="w-3.5 h-3.5 text-success" />
            Verified Capabilities
          </span>
          <span className="flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-card border border-border">
            <Lock className="w-3.5 h-3.5 text-accent" />
            Privacy Protected
          </span>
          <span className="flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-card border border-border">
            <BookOpen className="w-3.5 h-3.5 text-warning" />
            Portable Credentials
          </span>
        </div>
      </div>
    </footer>
  );
};
