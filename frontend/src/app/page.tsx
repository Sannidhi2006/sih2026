'use client';

import React from 'react';
import Link from 'next/link';
import { motion } from 'framer-motion';
import {
  Brain,
  Layers,
  Search,
  ShieldCheck,
  Zap,
  Award,
  ArrowRight,
  Sparkles,
  Cpu,
  Clock,
} from 'lucide-react';
import { SocraticChat } from '../components/SocraticChat';
import { usePopQuiz } from '../context/PopQuizContext';

export default function HomePage() {
  const { openPopQuiz } = usePopQuiz();

  return (
    <div className="space-y-8 pb-8">
      {/* Hero Welcome Banner */}
      <div className="relative p-6 sm:p-8 rounded-3xl bg-gradient-to-r from-accent/15 via-card to-card border border-border overflow-hidden glass-card">
        <div className="relative z-10 max-w-3xl space-y-3">
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-accent-subtle text-accent border border-accent/20 text-xs font-mono font-semibold">
            <Sparkles className="w-3.5 h-3.5" />
            <span>Living Evidence Graph of Human Capability</span>
          </div>

          <h1 className="text-2xl sm:text-4xl font-extrabold text-foreground tracking-tight">
            Self-Sovereign Socratic Engine
          </h1>

          <p className="text-sm sm:text-base text-foreground-secondary leading-relaxed">
            Move beyond static degrees and keyword resumes. Engage in rigorous, non-sycophantic Socratic
            dialogue verified by CAS symbolic oracles and sealed with StarkWare Stwo M31 Circle STARK proofs.
          </p>

          {/* Quick Hub Navigation Cards */}
          <div className="pt-3 grid grid-cols-1 sm:grid-cols-3 gap-3">
            <Link
              href="/learner"
              className="p-3.5 rounded-2xl bg-card/80 hover:bg-card border border-border hover:border-accent/40 shadow-subtle flex items-center justify-between transition-all group"
            >
              <div className="flex items-center gap-2.5">
                <div className="p-2 rounded-xl bg-accent-subtle text-accent">
                  <Brain className="w-4 h-4" />
                </div>
                <div>
                  <div className="font-semibold text-xs text-foreground group-hover:text-accent transition-colors">
                    Socratic Dialectic
                  </div>
                  <div className="text-[11px] text-foreground-muted">Interactive Learner Chat</div>
                </div>
              </div>
              <ArrowRight className="w-4 h-4 text-foreground-muted group-hover:text-accent group-hover:translate-x-0.5 transition-all" />
            </Link>

            <Link
              href="/graph"
              className="p-3.5 rounded-2xl bg-card/80 hover:bg-card border border-border hover:border-accent/40 shadow-subtle flex items-center justify-between transition-all group"
            >
              <div className="flex items-center gap-2.5">
                <div className="p-2 rounded-xl bg-purple-500/10 text-purple-500">
                  <Layers className="w-4 h-4" />
                </div>
                <div>
                  <div className="font-semibold text-xs text-foreground group-hover:text-purple-400 transition-colors">
                    Capability Graph
                  </div>
                  <div className="text-[11px] text-foreground-muted">10+ DAG Nodes & 7 Vectors</div>
                </div>
              </div>
              <ArrowRight className="w-4 h-4 text-foreground-muted group-hover:text-purple-400 group-hover:translate-x-0.5 transition-all" />
            </Link>

            <Link
              href="/employer"
              className="w-full text-left p-3.5 rounded-2xl bg-card/80 hover:bg-card border border-border hover:border-emerald-500/40 shadow-subtle flex items-center justify-between transition-all group"
            >
              <div className="flex items-center gap-2.5">
                <div className="p-2 rounded-xl bg-emerald-500/10 text-emerald-500">
                  <Search className="w-4 h-4" />
                </div>
                <div>
                  <div className="font-semibold text-xs text-foreground group-hover:text-emerald-500 transition-colors">
                    Employer Search
                  </div>
                  <div className="text-[11px] text-foreground-muted">Find Verified Candidates</div>
                </div>
              </div>
              <ArrowRight className="w-4 h-4 text-foreground-muted group-hover:text-emerald-500 group-hover:translate-x-0.5 transition-all" />
            </Link>
          </div>
        </div>
      </div>

      {/* Main Socratic Dialectic Sandbox with Side Stats */}
      <div className="grid grid-cols-1 lg:grid-cols-4 gap-6 items-start">
        {/* Socratic Chat Panel (3 Columns) */}
        <div className="lg:col-span-3">
          <SocraticChat />
        </div>

        {/* Side Telemetry & Quick Action Stats (1 Column) */}
        <div className="space-y-4">
          {/* Active Session Overview Card */}
          <div className="p-5 rounded-2xl bg-card border border-border shadow-card glass-card space-y-3.5">
            <h3 className="font-bold text-xs text-foreground uppercase tracking-wider flex items-center gap-2">
              <ShieldCheck className="w-4 h-4 text-success" />
              Active Session Telemetry
            </h3>

            <div className="space-y-2.5 text-xs">
              <div className="flex justify-between py-1.5 border-b border-border/60">
                <span className="text-foreground-secondary">Curriculum Target</span>
                <span className="font-semibold text-foreground">Graph Algorithms</span>
              </div>
              <div className="flex justify-between py-1.5 border-b border-border/60">
                <span className="text-foreground-secondary">Demonstrated State</span>
                <span className="font-bold text-success font-mono">94% DC</span>
              </div>
              <div className="flex justify-between py-1.5 border-b border-border/60">
                <span className="text-foreground-secondary">Sycophantic Drift</span>
                <span className="font-bold text-accent font-mono">0.02 (Optimal)</span>
              </div>
              <div className="flex justify-between py-1.5">
                <span className="text-foreground-secondary">Hardware Enclave</span>
                <span className="font-mono text-[10px] text-foreground-muted">AMD SEV-SNP TEE</span>
              </div>
            </div>

            <button
              type="button"
              onClick={() => openPopQuiz()}
              className="w-full py-2.5 px-3 rounded-xl bg-warning-subtle text-warning border border-warning/30 hover:bg-warning/20 font-medium text-xs flex items-center justify-center gap-2 transition-colors shadow-subtle"
            >
              <Zap className="w-3.5 h-3.5 fill-current" />
              <span>Test Knowledge Decay</span>
            </button>
          </div>

          {/* 7 Evidence Vectors Snapshot */}
          <div className="p-5 rounded-2xl bg-card border border-border shadow-card glass-card space-y-3">
            <div className="flex items-center justify-between">
              <h3 className="font-bold text-xs text-foreground uppercase tracking-wider">
                7 Evidence Vectors
              </h3>
              <Link href="/graph" className="text-[11px] text-accent hover:underline font-mono">
                Explore DAG ↗
              </Link>
            </div>

            <div className="space-y-2 text-xs">
              {[
                { name: 'v1: Questioning', score: 0.91, color: 'bg-indigo-500' },
                { name: 'v2: Application (CAS)', score: 0.96, color: 'bg-blue-500' },
                { name: 'v3: Transfer', score: 0.88, color: 'bg-emerald-500' },
                { name: 'v4: Explanation (PoTI)', score: 0.92, color: 'bg-cyan-500' },
                { name: 'v5: Struggle', score: 0.84, color: 'bg-amber-500' },
                { name: 'v6: Recovery', score: 0.95, color: 'bg-teal-500' },
                { name: 'v7: Retention', score: 0.94, color: 'bg-purple-500' },
              ].map((v, i) => (
                <div key={i} className="space-y-1">
                  <div className="flex justify-between text-[11px]">
                    <span className="text-foreground-secondary">{v.name}</span>
                    <span className="font-mono font-semibold text-foreground">
                      {(v.score * 100).toFixed(0)}%
                    </span>
                  </div>
                  <div className="h-1.5 bg-surface rounded-full overflow-hidden">
                    <div
                      className={`h-full ${v.color} rounded-full`}
                      style={{ width: `${v.score * 100}%` }}
                    />
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
