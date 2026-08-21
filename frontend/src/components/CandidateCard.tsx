'use client';

import React from 'react';
import { motion } from 'framer-motion';
import {
  ShieldCheck,
  Award,
  ArrowUpRight,
  Sparkles,
  MapPin,
  CheckCircle2,
  Lock,
} from 'lucide-react';
import { VerifiedCandidate } from '../types/employer';

interface CandidateCardProps {
  candidate: VerifiedCandidate;
  onInspectDossier: (candidate: VerifiedCandidate) => void;
}

export const CandidateCard: React.FC<CandidateCardProps> = ({
  candidate,
  onInspectDossier,
}) => {
  const v = candidate.evidence_vectors;

  return (
    <motion.div
      initial={{ opacity: 0, y: 15 }}
      animate={{ opacity: 1, y: 0 }}
      whileHover={{ y: -3 }}
      transition={{ duration: 0.2 }}
      className="p-5 sm:p-6 rounded-2xl bg-card border border-border/80 shadow-subtle hover:border-accent/40 transition-all glass-card space-y-4"
    >
      {/* Header Row */}
      <div className="flex flex-wrap items-start justify-between gap-3">
        <div className="flex items-center gap-3">
          {candidate.avatar_url ? (
            // eslint-disable-next-line @next/next/no-img-element
            <img
              src={candidate.avatar_url}
              alt={candidate.name}
              className="w-12 h-12 rounded-2xl object-cover border border-border shadow-sm"
            />
          ) : (
            <div className="w-12 h-12 rounded-2xl bg-accent-subtle text-accent font-bold flex items-center justify-center border border-accent/30 text-base">
              {candidate.name.slice(0, 2).toUpperCase()}
            </div>
          )}

          <div>
            <div className="flex items-center gap-2">
              <h3 className="font-bold text-foreground text-base">{candidate.name}</h3>
              <span className="text-[11px] font-mono text-foreground-muted">
                ({candidate.pseudonym_id})
              </span>
            </div>
            <p className="text-xs text-foreground-secondary mt-0.5">
              {candidate.headline} • <span className="text-foreground-muted">{candidate.location}</span>
            </p>
          </div>
        </div>

        {/* Match Score Badge */}
        <div className="flex flex-col items-end">
          <div className="flex items-center gap-1.5 px-3 py-1 rounded-xl bg-accent-subtle text-accent border border-accent/30 font-mono text-xs font-bold shadow-subtle">
            <Sparkles className="w-3.5 h-3.5" />
            <span>{(candidate.match_score * 100).toFixed(1)}% Match</span>
          </div>
          <span className="text-[10px] text-foreground-muted font-mono mt-0.5">
            95% CI: [{(candidate.confidence_interval_95[0] * 100).toFixed(1)}%,{' '}
            {(candidate.confidence_interval_95[1] * 100).toFixed(1)}%]
          </span>
        </div>
      </div>

      {/* Capability Bio Summary */}
      <p className="text-xs text-foreground-secondary leading-relaxed bg-surface/40 p-3 rounded-xl border border-border">
        {candidate.bio}
      </p>

      {/* 7 Evidence Vectors Sparkline Display */}
      <div className="space-y-1.5">
        <div className="text-[10px] font-semibold text-foreground-muted uppercase tracking-wider font-mono">
          The 7 Evidence Vectors Profile
        </div>
        <div className="grid grid-cols-7 gap-1.5 text-center">
          {[
            { label: 'v1: Quest', val: v.v1_questioning, color: 'bg-indigo-500' },
            { label: 'v2: Appl', val: v.v2_application, color: 'bg-blue-500' },
            { label: 'v3: Trans', val: v.v3_transfer, color: 'bg-emerald-500' },
            { label: 'v4: Expl', val: v.v4_explanation, color: 'bg-cyan-500' },
            { label: 'v5: Strug', val: v.v5_struggle, color: 'bg-amber-500' },
            { label: 'v6: Recov', val: v.v6_recovery, color: 'bg-teal-500' },
            { label: 'v7: Reten', val: v.v7_temporal_retention, color: 'bg-purple-500' },
          ].map((item, idx) => (
            <div key={idx} className="p-1.5 rounded-lg bg-surface border border-border/60 space-y-1">
              <div className="text-[9px] text-foreground-muted font-mono">{item.label}</div>
              <div className="h-1.5 bg-card rounded-full overflow-hidden">
                <div
                  className={`h-full ${item.color} rounded-full`}
                  style={{ width: `${item.val * 100}%` }}
                />
              </div>
              <div className="text-[10px] font-mono font-bold text-foreground">
                {(item.val * 100).toFixed(0)}%
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Verified Competency Badges */}
      <div className="flex flex-wrap gap-1.5 pt-1">
        {candidate.verified_competencies.map((comp) => (
          <span
            key={comp.node_id}
            className="flex items-center gap-1 px-2.5 py-1 rounded-lg bg-success-subtle text-success border border-success/30 text-[11px] font-medium"
          >
            <CheckCircle2 className="w-3 h-3" />
            <span>{comp.node_title}</span>
          </span>
        ))}
      </div>

      {/* Card Footer: Attestation Seal & Inspect Button */}
      <div className="flex flex-wrap items-center justify-between gap-3 pt-3 border-t border-border/60">
        <div className="flex items-center gap-1.5 text-xs text-foreground-secondary font-mono">
          <ShieldCheck className="w-4 h-4 text-success" />
          <span>AMD SEV-SNP TEE • Stwo M31 STARK Valid</span>
        </div>

        <button
          type="button"
          onClick={() => onInspectDossier(candidate)}
          className="flex items-center gap-1.5 px-4 py-2 rounded-xl bg-accent text-white hover:bg-accent-hover text-xs font-semibold shadow-subtle transition-all"
        >
          <span>Inspect Capability Dossier</span>
          <ArrowUpRight className="w-3.5 h-3.5" />
        </button>
      </div>
    </motion.div>
  );
};
