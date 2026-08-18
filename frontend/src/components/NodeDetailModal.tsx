'use client';

import React, { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
  X,
  ShieldCheck,
  Award,
  Copy,
  Check,
  Download,
  ExternalLink,
  Zap,
  Activity,
  Layers,
  Cpu,
  Clock,
  ArrowRight,
} from 'lucide-react';
import { SkillNode } from '../types/graph';
import { truncateHash } from '../lib/utils';

interface NodeDetailModalProps {
  node: SkillNode | null;
  isOpen: boolean;
  onClose: () => void;
  onLaunchFeynman?: (nodeId: string, nodeTitle: string) => void;
  onTriggerDecayQuiz?: (nodeId: string) => void;
}

export const NodeDetailModal: React.FC<NodeDetailModalProps> = ({
  node,
  isOpen,
  onClose,
  onLaunchFeynman,
  onTriggerDecayQuiz,
}) => {
  const [copiedKey, setCopiedKey] = useState<string | null>(null);

  if (!isOpen || !node) return null;

  const handleCopy = (key: string, text: string) => {
    navigator.clipboard.writeText(text);
    setCopiedKey(key);
    setTimeout(() => setCopiedKey(null), 2000);
  };

  const handleDownloadVC = () => {
    const vcPayload = {
      '@context': [
        'https://www.w3.org/2018/credentials/v1',
        'https://purl.imsglobal.org/spec/ob/v3p0/context.json',
      ],
      id: node.proof_metadata?.w3c_vc_id || `urn:uuid:${node.id}`,
      type: ['VerifiableCredential', 'OpenBadgeCredential'],
      issuer: {
        id: 'did:smitrace:socratic-engine-enclave-v1',
        name: 'Smitrace Self-Sovereign Socratic Engine',
      },
      issuanceDate: node.proof_metadata?.issued_at_utc || new Date().toISOString(),
      credentialSubject: {
        id: 'did:key:z6MkuT...learner',
        capabilityId: node.id,
        capabilityTitle: node.title,
        status: node.state,
        evidenceVectors: node.evidence_vectors,
        potiScore: node.poti_score,
      },
      proof: {
        type: 'StwoM31CircleStarkProof2026',
        created: node.proof_metadata?.issued_at_utc,
        proofHash: node.proof_metadata?.proof_hash,
        teePcr0: node.proof_metadata?.pcr0_enclave_measurement,
      },
    };

    const blob = new Blob([JSON.stringify(vcPayload, null, 2)], {
      type: 'application/json',
    });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `w3c-credential-${node.id}.json`;
    a.click();
    URL.revokeObjectURL(url);
  };

  const vectors = [
    {
      key: 'v1',
      name: 'v1: Questioning',
      score: node.evidence_vectors.v1_questioning,
      desc: 'Epistemic inquiry depth & non-sycophantic probe entropy',
      color: 'bg-indigo-500',
    },
    {
      key: 'v2',
      name: 'v2: Application',
      score: node.evidence_vectors.v2_application,
      desc: 'CAS / Lean 4 deterministic step execution & proof validity',
      color: 'bg-blue-500',
    },
    {
      key: 'v3',
      name: 'v3: Transfer',
      score: node.evidence_vectors.v3_transfer,
      desc: 'Cross-domain Poincaré hyperbolic manifold isomorphism',
      color: 'bg-emerald-500',
    },
    {
      key: 'v4',
      name: 'v4: Explanation',
      score: node.evidence_vectors.v4_explanation,
      desc: 'Proof of Teaching Insight (PoTI) reverse-teaching score',
      color: 'bg-cyan-500',
    },
    {
      key: 'v5',
      name: 'v5: Struggle',
      score: node.evidence_vectors.v5_struggle,
      desc: 'Productive cognitive friction & error boundary exploration',
      color: 'bg-amber-500',
    },
    {
      key: 'v6',
      name: 'v6: Recovery',
      score: node.evidence_vectors.v6_recovery,
      desc: 'Autonomous error repair without direct hint leakage',
      color: 'bg-teal-500',
    },
    {
      key: 'v7',
      name: 'v7: Retention',
      score: node.evidence_vectors.v7_temporal_retention,
      desc: 'Ebbinghaus memory curve stability & recall half-life',
      color: 'bg-purple-500',
    },
  ];

  return (
    <AnimatePresence>
      <div className="fixed inset-0 z-50 flex items-center justify-center p-4">
        {/* Backdrop */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          onClick={onClose}
          className="fixed inset-0 bg-black/60 backdrop-blur-md"
        />

        {/* Modal Content */}
        <motion.div
          initial={{ opacity: 0, scale: 0.95, y: 20 }}
          animate={{ opacity: 1, scale: 1, y: 0 }}
          exit={{ opacity: 0, scale: 0.95, y: 20 }}
          transition={{ type: 'spring', damping: 24, stiffness: 300 }}
          className="relative w-full max-w-3xl bg-card border border-border rounded-2xl shadow-card overflow-hidden z-10 flex flex-col max-h-[90vh]"
        >
          {/* Header */}
          <div className="flex items-center justify-between px-6 py-4 border-b border-border bg-surface/60">
            <div className="flex items-center gap-3">
              <div className="p-2.5 rounded-xl bg-accent-subtle text-accent border border-accent/20">
                <Layers className="w-5 h-5" />
              </div>
              <div>
                <div className="flex items-center gap-2">
                  <h3 className="font-bold text-foreground text-base sm:text-lg">
                    {node.title}
                  </h3>
                  {node.state === 'DEMONSTRATED_COMPETENCE' && (
                    <span className="flex items-center gap-1 text-[11px] font-semibold px-2.5 py-0.5 rounded-full bg-success-subtle text-success border border-success/30">
                      <Award className="w-3 h-3" /> Demonstrated Competence
                    </span>
                  )}
                  {node.state === 'DECAY_WARNING' && (
                    <span className="flex items-center gap-1 text-[11px] font-semibold px-2.5 py-0.5 rounded-full bg-warning-subtle text-warning border border-warning/30">
                      <Clock className="w-3 h-3" /> Decay Warning
                    </span>
                  )}
                </div>
                <p className="text-xs text-foreground-secondary mt-0.5">
                  Category: <span className="font-medium text-foreground">{node.category}</span> • Bloom Level {node.bloom_level}
                </p>
              </div>
            </div>

            <button
              type="button"
              onClick={onClose}
              className="p-1.5 rounded-lg text-foreground-muted hover:text-foreground hover:bg-surface transition-colors"
            >
              <X className="w-5 h-5" />
            </button>
          </div>

          {/* Body */}
          <div className="p-6 overflow-y-auto space-y-6">
            {/* Description */}
            <p className="text-sm text-foreground-secondary leading-relaxed bg-surface/40 p-3.5 rounded-xl border border-border">
              {node.description}
            </p>

            {/* 7 Evidence Vectors Breakdown */}
            <div className="space-y-3">
              <div className="flex items-center justify-between">
                <h4 className="text-xs font-bold text-foreground uppercase tracking-wider flex items-center gap-2">
                  <Activity className="w-4 h-4 text-accent" />
                  The 7 Evidence Vectors Breakdown
                </h4>
                <span className="text-xs font-mono text-accent font-semibold">
                  pyKT Mastery: {(node.pykt_probability * 100).toFixed(0)}%
                </span>
              </div>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                {vectors.map((vec) => (
                  <div
                    key={vec.key}
                    className="p-3 rounded-xl bg-surface/50 border border-border space-y-1.5"
                  >
                    <div className="flex justify-between items-center text-xs">
                      <span className="font-semibold text-foreground">{vec.name}</span>
                      <span className="font-mono font-bold text-accent">
                        {(vec.score * 100).toFixed(0)}%
                      </span>
                    </div>
                    <div className="h-2 bg-card rounded-full overflow-hidden">
                      <motion.div
                        initial={{ width: 0 }}
                        animate={{ width: `${vec.score * 100}%` }}
                        transition={{ duration: 0.6, ease: 'easeOut' }}
                        className={`h-full ${vec.color} rounded-full`}
                      />
                    </div>
                    <p className="text-[10px] text-foreground-muted leading-tight">{vec.desc}</p>
                  </div>
                ))}
              </div>
            </div>

            {/* Cryptographic Attestation & Hardware TEE Section */}
            {node.proof_metadata && (
              <div className="p-4 rounded-xl bg-surface/70 border border-border space-y-3">
                <div className="flex items-center justify-between">
                  <h4 className="text-xs font-bold text-foreground uppercase tracking-wider flex items-center gap-1.5">
                    <ShieldCheck className="w-4 h-4 text-success" />
                    Cryptographic Proof & Enclave Seal
                  </h4>
                  <span className="text-[10px] font-mono px-2 py-0.5 rounded bg-success-subtle text-success border border-success/30">
                    {node.proof_metadata.verification_status}
                  </span>
                </div>

                <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5 text-xs">
                  {/* Prover System */}
                  <div className="p-2.5 rounded-lg bg-card border border-border">
                    <div className="text-[10px] text-foreground-muted font-mono">Prover Substrate</div>
                    <div className="font-semibold text-foreground mt-0.5">
                      {node.proof_metadata.proof_system}
                    </div>
                  </div>

                  {/* Issued Timestamp */}
                  <div className="p-2.5 rounded-lg bg-card border border-border">
                    <div className="text-[10px] text-foreground-muted font-mono">Issued UTC</div>
                    <div className="font-semibold text-foreground mt-0.5">
                      {new Date(node.proof_metadata.issued_at_utc).toLocaleString()}
                    </div>
                  </div>

                  {/* STARK Proof Hash */}
                  <div className="p-2.5 rounded-lg bg-card border border-border sm:col-span-2">
                    <div className="flex items-center justify-between text-[10px] text-foreground-muted font-mono">
                      <span>Stwo M31 STARK Hash</span>
                      <button
                        type="button"
                        onClick={() => handleCopy('proof', node.proof_metadata?.proof_hash || '')}
                        className="flex items-center gap-1 text-accent hover:underline"
                      >
                        {copiedKey === 'proof' ? <Check className="w-3 h-3 text-success" /> : <Copy className="w-3 h-3" />}
                        {copiedKey === 'proof' ? 'Copied' : 'Copy'}
                      </button>
                    </div>
                    <code className="block font-mono text-[11px] text-foreground break-all mt-1">
                      {node.proof_metadata.proof_hash}
                    </code>
                  </div>

                  {/* TEE PCR0 Quote */}
                  <div className="p-2.5 rounded-lg bg-card border border-border sm:col-span-2">
                    <div className="flex items-center justify-between text-[10px] text-foreground-muted font-mono">
                      <span>GCP AMD SEV-SNP TEE PCR0 Quote</span>
                      <button
                        type="button"
                        onClick={() => handleCopy('pcr0', node.proof_metadata?.pcr0_enclave_measurement || '')}
                        className="flex items-center gap-1 text-accent hover:underline"
                      >
                        {copiedKey === 'pcr0' ? <Check className="w-3 h-3 text-success" /> : <Copy className="w-3 h-3" />}
                        {copiedKey === 'pcr0' ? 'Copied' : 'Copy'}
                      </button>
                    </div>
                    <code className="block font-mono text-[11px] text-foreground break-all mt-1">
                      {node.proof_metadata.pcr0_enclave_measurement}
                    </code>
                  </div>
                </div>
              </div>
            )}

            {/* Prerequisites */}
            {node.prerequisites.length > 0 && (
              <div>
                <h4 className="text-xs font-bold text-foreground uppercase tracking-wider mb-2">
                  Prerequisites Required
                </h4>
                <div className="flex flex-wrap gap-2">
                  {node.prerequisites.map((prereqId) => (
                    <span
                      key={prereqId}
                      className="px-2.5 py-1 rounded-lg bg-surface border border-border font-mono text-xs text-foreground-secondary"
                    >
                      {prereqId}
                    </span>
                  ))}
                </div>
              </div>
            )}
          </div>

          {/* Footer Actions */}
          <div className="flex flex-wrap items-center justify-between gap-3 px-6 py-4 border-t border-border bg-surface/50">
            <div className="flex items-center gap-2">
              <button
                type="button"
                onClick={handleDownloadVC}
                className="flex items-center gap-1.5 px-3 py-2 rounded-xl bg-card hover:bg-card-hover border border-border text-foreground text-xs font-medium transition-colors shadow-subtle"
              >
                <Download className="w-3.5 h-3.5" />
                <span>Export W3C VC</span>
              </button>

              {node.state === 'DECAY_WARNING' && onTriggerDecayQuiz && (
                <button
                  type="button"
                  onClick={() => {
                    onClose();
                    onTriggerDecayQuiz(node.id);
                  }}
                  className="flex items-center gap-1.5 px-3 py-2 rounded-xl bg-warning-subtle text-warning border border-warning/30 hover:bg-warning/20 text-xs font-medium transition-colors"
                >
                  <Clock className="w-3.5 h-3.5" />
                  <span>Restore Decay Pop-Quiz</span>
                </button>
              )}
            </div>

            {onLaunchFeynman && (
              <button
                type="button"
                onClick={() => {
                  onClose();
                  onLaunchFeynman(node.id, node.title);
                }}
                className="flex items-center gap-1.5 px-4 py-2 rounded-xl bg-accent text-white hover:bg-accent-hover text-xs font-medium transition-colors shadow-subtle"
              >
                <Zap className="w-3.5 h-3.5 fill-current" />
                <span>Launch Feynman Challenge</span>
              </button>
            )}
          </div>
        </motion.div>
      </div>
    </AnimatePresence>
  );
};
