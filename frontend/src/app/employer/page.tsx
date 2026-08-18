'use client';

import React from 'react';
import { Search, ShieldCheck, Sparkles, Building2, CreditCard } from 'lucide-react';
import { EmployerSearch } from '../../components/EmployerSearch';

export default function EmployerPage() {
  return (
    <div className="space-y-6 pb-8">
      {/* Header Banner */}
      <div className="flex flex-wrap items-center justify-between gap-4 p-5 rounded-2xl bg-card border border-border glass-card">
        <div>
          <div className="flex items-center gap-2">
            <h1 className="text-xl sm:text-2xl font-bold text-foreground">
              Employer Semantic Capability Search
            </h1>
            <span className="text-xs font-mono font-semibold px-2 py-0.5 rounded-full bg-accent-subtle text-accent border border-accent/20">
              Talent Discovery
            </span>
          </div>
          <p className="text-xs text-foreground-secondary mt-1">
            Query candidates by verified multi-vector capabilities rather than keyword resumes. Cryptographically sealed with Stwo M31 STARKs.
          </p>
        </div>

        {/* Enterprise Stripe API Balance Card */}
        <div className="flex items-center gap-3 px-3.5 py-2 rounded-xl bg-surface border border-border">
          <CreditCard className="w-4 h-4 text-accent" />
          <div className="text-xs">
            <div className="text-foreground font-semibold">Enterprise Talent Plan</div>
            <div className="text-foreground-muted font-mono text-[10px]">
              48 Search Credits Remaining
            </div>
          </div>
        </div>
      </div>

      {/* Semantic Search Component */}
      <EmployerSearch />
    </div>
  );
}
