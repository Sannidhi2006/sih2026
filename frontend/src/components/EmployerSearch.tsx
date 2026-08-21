'use client';

import React, { useState, useMemo } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
  Search,
  SlidersHorizontal,
  Sparkles,
  ShieldCheck,
  Award,
  Filter,
  CheckCircle2,
  ChevronDown,
  ChevronUp,
  RotateCcw,
} from 'lucide-react';
import { VerifiedCandidate, EmployerSearchFilter } from '../types/employer';
import { MOCK_CANDIDATES } from '../data/mockCandidates';
import { CandidateCard } from './CandidateCard';
import { CandidateDossierModal } from './CandidateDossierModal';

interface EmployerSearchProps {
  candidates?: VerifiedCandidate[];
}

const QUICK_SUGGESTIONS = [
  {
    label: '🌐 Distributed Consensus',
    query: 'Distributed systems engineers who master Raft leader election, split-brain recovery, and lock-free concurrency',
  },
  {
    label: '🛡️ ZK Verification',
    query: 'Systems programmers with proven ability in Zero-Knowledge proof generation, Circle STARKs, finite field arithmetic, and formal verification',
  },
  {
    label: '🤖 AI-Assisted SWE',
    query: 'Software engineers who excel at AI-assisted development while actively detecting sycophantic drift, edge-case hallucinations, and incorrect code',
  },
  {
    label: '⚡ Graph Reasoning',
    query: 'Engineers who can independently reason about graph algorithms, topological sorting, and cycle detection without AI spoon-feeding',
  },
];

export const EmployerSearch: React.FC<EmployerSearchProps> = ({
  candidates = MOCK_CANDIDATES,
}) => {
  const [query, setQuery] = useState<string>('');
  const [showSliders, setShowSliders] = useState<boolean>(false);
  const [selectedCandidate, setSelectedCandidate] = useState<VerifiedCandidate | null>(null);

  // Vector Thresholds
  const [thresholds, setThresholds] = useState({
    minCompetence: 0.80,
    minPoTI: 0.85,
    minV1: 0.80,
    minV2: 0.80,
    minV4: 0.80,
  });

  const [requireCAS, setRequireCAS] = useState<boolean>(false);

  const filteredCandidates = useMemo(() => {
    return candidates.filter((c) => {
      const q = query.toLowerCase();
      const matchesQuery =
        !query ||
        c.name.toLowerCase().includes(q) ||
        c.headline.toLowerCase().includes(q) ||
        c.bio.toLowerCase().includes(q) ||
        c.verified_competencies.some((k) => k.node_title.toLowerCase().includes(q));

      const matchesCompetence = c.match_score >= thresholds.minCompetence;
      const matchesPoTI = c.overall_poti_average >= thresholds.minPoTI;
      const matchesV1 = c.evidence_vectors.v1_questioning >= thresholds.minV1;
      const matchesV2 = c.evidence_vectors.v2_application >= thresholds.minV2;
      const matchesV4 = c.evidence_vectors.v4_explanation >= thresholds.minV4;
      const matchesCAS = !requireCAS || c.cas_proof_trails_count >= 30;

      return (
        matchesQuery &&
        matchesCompetence &&
        matchesPoTI &&
        matchesV1 &&
        matchesV2 &&
        matchesV4 &&
        matchesCAS
      );
    });
  }, [candidates, query, thresholds, requireCAS]);

  const handleResetFilters = () => {
    setQuery('');
    setThresholds({
      minCompetence: 0.80,
      minPoTI: 0.85,
      minV1: 0.80,
      minV2: 0.80,
      minV4: 0.80,
    });
    setRequireCAS(false);
  };

  return (
    <div className="w-full space-y-6">
      {/* Search Input & Controls Panel */}
      <div className="p-6 rounded-2xl bg-card border border-border/80 shadow-card glass-card space-y-4">
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-2">
            <Sparkles className="w-5 h-5 text-accent" />
            <h2 className="font-bold text-foreground text-base sm:text-lg">
              Semantic Capability Discovery
            </h2>
          </div>
          <span className="text-xs font-mono text-foreground-muted">
            Stwo M31 STARK & TEE Verified Candidates
          </span>
        </div>

        {/* Natural Language Query Bar */}
        <div className="relative">
          <Search className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-foreground-muted" />
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Describe the capabilities, reasoning patterns, or problem-solving traits you need (e.g. 'Engineers who reason through distributed consensus under network partitions')..."
            className="w-full pl-12 pr-28 py-3.5 rounded-xl bg-surface border border-border focus:outline-none focus:ring-2 focus:ring-accent/50 text-foreground text-sm placeholder:text-foreground-muted/70 shadow-inner"
          />
          <button
            type="button"
            onClick={() => setShowSliders(!showSliders)}
            className={`absolute right-2.5 top-1/2 -translate-y-1/2 flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-medium border transition-colors ${
              showSliders
                ? 'bg-accent text-white border-accent'
                : 'bg-card hover:bg-surface text-foreground-secondary border-border'
            }`}
          >
            <SlidersHorizontal className="w-3.5 h-3.5" />
            <span>Filters</span>
            {showSliders ? <ChevronUp className="w-3 h-3" /> : <ChevronDown className="w-3 h-3" />}
          </button>
        </div>

        {/* Quick Suggestion Chips */}
        <div className="flex items-center gap-2 overflow-x-auto pb-1 text-xs">
          <span className="text-foreground-muted font-mono text-[11px] whitespace-nowrap">
            Quick Inquiries:
          </span>
          {QUICK_SUGGESTIONS.map((item, idx) => (
            <button
              key={idx}
              type="button"
              onClick={() => setQuery(item.query)}
              className="px-3 py-1 rounded-full bg-surface hover:bg-card-hover border border-border whitespace-nowrap text-foreground-secondary hover:text-foreground text-[11px] transition-colors"
            >
              {item.label}
            </button>
          ))}
        </div>

        {/* Collapsible Threshold Sliders Panel */}
        <AnimatePresence>
          {showSliders && (
            <motion.div
              initial={{ opacity: 0, height: 0 }}
              animate={{ opacity: 1, height: 'auto' }}
              exit={{ opacity: 0, height: 0 }}
              className="pt-4 border-t border-border space-y-4"
            >
              <div className="flex items-center justify-between">
                <span className="text-xs font-bold text-foreground uppercase tracking-wider">
                  Multi-Vector Minimum Thresholds
                </span>
                <button
                  type="button"
                  onClick={handleResetFilters}
                  className="flex items-center gap-1 text-[11px] text-accent hover:underline"
                >
                  <RotateCcw className="w-3 h-3" />
                  <span>Reset All</span>
                </button>
              </div>

              <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
                {/* Min Competence */}
                <div className="space-y-1.5 p-3 rounded-xl bg-surface/50 border border-border">
                  <div className="flex justify-between text-xs">
                    <span className="text-foreground-secondary">Match Score</span>
                    <span className="font-mono font-bold text-accent">
                      {(thresholds.minCompetence * 100).toFixed(0)}%
                    </span>
                  </div>
                  <input
                    type="range"
                    min="0.5"
                    max="0.95"
                    step="0.05"
                    value={thresholds.minCompetence}
                    onChange={(e) =>
                      setThresholds((prev) => ({
                        ...prev,
                        minCompetence: parseFloat(e.target.value),
                      }))
                    }
                    className="w-full accent-accent h-1.5 bg-card rounded-lg"
                  />
                </div>

                {/* Min PoTI */}
                <div className="space-y-1.5 p-3 rounded-xl bg-surface/50 border border-border">
                  <div className="flex justify-between text-xs">
                    <span className="text-foreground-secondary">Min PoTI Score</span>
                    <span className="font-mono font-bold text-warning">
                      {(thresholds.minPoTI * 100).toFixed(0)}%
                    </span>
                  </div>
                  <input
                    type="range"
                    min="0.5"
                    max="0.95"
                    step="0.05"
                    value={thresholds.minPoTI}
                    onChange={(e) =>
                      setThresholds((prev) => ({
                        ...prev,
                        minPoTI: parseFloat(e.target.value),
                      }))
                    }
                    className="w-full accent-warning h-1.5 bg-card rounded-lg"
                  />
                </div>

                {/* Min CAS/Application */}
                <div className="space-y-1.5 p-3 rounded-xl bg-surface/50 border border-border">
                  <div className="flex justify-between text-xs">
                    <span className="text-foreground-secondary">Min Application</span>
                    <span className="font-mono font-bold text-success">
                      {(thresholds.minV2 * 100).toFixed(0)}%
                    </span>
                  </div>
                  <input
                    type="range"
                    min="0.5"
                    max="0.95"
                    step="0.05"
                    value={thresholds.minV2}
                    onChange={(e) =>
                      setThresholds((prev) => ({
                        ...prev,
                        minV2: parseFloat(e.target.value),
                      }))
                    }
                    className="w-full accent-success h-1.5 bg-card rounded-lg"
                  />
                </div>
              </div>

              {/* Toggles */}
              <div className="flex items-center gap-4 text-xs pt-1">
                <label className="flex items-center gap-2 cursor-pointer text-foreground-secondary">
                  <input
                    type="checkbox"
                    checked={requireCAS}
                    onChange={(e) => setRequireCAS(e.target.checked)}
                    className="w-4 h-4 rounded text-accent focus:ring-accent border-border"
                  />
                  <span>Require &gt;= 30 CAS / Lean 4 Formal Verification Trails</span>
                </label>
              </div>
            </motion.div>
          )}
        </AnimatePresence>
      </div>

      {/* Search Results Summary */}
      <div className="flex items-center justify-between px-2 text-xs text-foreground-muted font-mono">
        <span>
          Showing {filteredCandidates.length} of {candidates.length} verified candidate profiles
        </span>
        <span>Billed via Stripe API (1 Query Credit)</span>
      </div>

      {/* Candidate Cards Grid */}
      <div className="space-y-4">
        {filteredCandidates.length > 0 ? (
          filteredCandidates.map((cand) => (
            <CandidateCard
              key={cand.id}
              candidate={cand}
              onInspectDossier={(c) => setSelectedCandidate(c)}
            />
          ))
        ) : (
          <div className="py-12 text-center rounded-2xl bg-card border border-border space-y-3">
            <p className="text-sm font-medium text-foreground">No candidate profiles match this threshold filter.</p>
            <button
              type="button"
              onClick={handleResetFilters}
              className="px-4 py-2 rounded-xl bg-accent text-white text-xs font-semibold hover:bg-accent-hover"
            >
              Reset Filters
            </button>
          </div>
        )}
      </div>

      {/* Candidate Deep-Dive Dossier Modal */}
      <CandidateDossierModal
        candidate={selectedCandidate}
        isOpen={Boolean(selectedCandidate)}
        onClose={() => setSelectedCandidate(null)}
      />
    </div>
  );
};
