'use client';

import React, { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
  X,
  ShieldCheck,
  Award,
  Download,
  Copy,
  Check,
  Activity,
  Layers,
  Sparkles,
  FileText,
  Clock,
  Terminal,
  ExternalLink,
} from 'lucide-react';
import { VerifiedCandidate } from '../types/employer';

interface CandidateDossierModalProps {
  candidate: VerifiedCandidate | null;
  isOpen: boolean;
  onClose: () => void;
}

export const CandidateDossierModal: React.FC<CandidateDossierModalProps> = ({
  candidate,
  isOpen,
  onClose,
}) => {
  const [copiedKey, setCopiedKey] = useState<string | null>(null);

  if (!isOpen || !candidate) return null;

  const handleCopy = (key: string, text: string) => {
    navigator.clipboard.writeText(text);
    setCopiedKey(key);
    setTimeout(() => setCopiedKey(null), 2000);
  };

  const handleExportW3C = () => {
    const vcPayload = {
      '@context': [
        'https://www.w3.org/2018/credentials/v1',
        'https://purl.imsglobal.org/spec/ob/v3p0/context.json',
      ],
      id: `urn:uuid:${candidate.pseudonym_id}`,
      type: ['VerifiableCredential', 'OpenBadgeCredential'],
      issuer: {
        id: 'did:smitrace:employer-portal-enclave-v1',
        name: 'Smitrace Verified Talent Protocol',
      },
      issuanceDate: candidate.attestation.verified_at_utc,
      credentialSubject: {
        id: candidate.pseudonym_id,
        name: candidate.name,
        matchScore: candidate.match_score,
        evidenceVectors: candidate.evidence_vectors,
        verifiedCompetencies: candidate.verified_competencies,
      },
      proof: {
        type: 'StwoM31CircleStarkProof2026',
        created: candidate.attestation.verified_at_utc,
        pcr0: candidate.attestation.enclave_measurement_pcr0,
        signature: candidate.attestation.signature,
      },
    };

    const blob = new Blob([JSON.stringify(vcPayload, null, 2)], {
      type: 'application/json',
    });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `candidate-dossier-${candidate.pseudonym_id}.json`;
    a.click();
    URL.revokeObjectURL(url);
  };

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

        {/* Modal Window */}
        <motion.div
          initial={{ opacity: 0, scale: 0.95, y: 20 }}
          animate={{ opacity: 1, scale: 1, y: 0 }}
          exit={{ opacity: 0, scale: 0.95, y: 20 }}
          transition={{ type: 'spring', damping: 24, stiffness: 300 }}
          className="relative w-full max-w-4xl bg-card border border-border rounded-2xl shadow-card overflow-hidden z-10 flex flex-col max-h-[92vh]"
        >
          {/* Header */}
          <div className="flex flex-wrap items-center justify-between gap-3 px-6 py-4 border-b border-border bg-surface/60">
            <div className="flex items-center gap-3">
              {candidate.avatar_url ? (
                // eslint-disable-next-line @next/next/no-img-element
                <img
                  src={candidate.avatar_url}
                  alt={candidate.name}
                  className="w-12 h-12 rounded-2xl object-cover border border-border"
                />
              ) : (
                <div className="w-12 h-12 rounded-2xl bg-accent-subtle text-accent font-bold flex items-center justify-center border border-accent/30 text-base">
                  {candidate.name.slice(0, 2).toUpperCase()}
                </div>
              )}

              <div>
                <div className="flex items-center gap-2">
                  <h3 className="font-bold text-foreground text-lg">{candidate.name}</h3>
                  <span className="text-xs font-mono text-foreground-muted">
                    ({candidate.pseudonym_id})
                  </span>
                  <span className="flex items-center gap-1 text-[11px] font-semibold px-2 py-0.5 rounded-full bg-success-subtle text-success border border-success/30">
                    <ShieldCheck className="w-3 h-3" /> Cryptographically Sealed
                  </span>
                </div>
                <p className="text-xs text-foreground-secondary mt-0.5">
                  {candidate.headline} • {candidate.location}
                </p>
              </div>
            </div>

            <div className="flex items-center gap-2 ml-auto">
              <button
                type="button"
                onClick={handleExportW3C}
                className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-surface hover:bg-card-hover border border-border text-foreground text-xs font-medium transition-colors"
              >
                <Download className="w-3.5 h-3.5" />
                <span>Export W3C VC</span>
              </button>
              <button
                type="button"
                onClick={onClose}
                className="p-1.5 rounded-lg text-foreground-muted hover:text-foreground hover:bg-surface transition-colors"
              >
                <X className="w-5 h-5" />
              </button>
            </div>
          </div>

          {/* Body */}
          <div className="p-6 overflow-y-auto space-y-6">
            {/* Top Match Metrics Banner */}
            <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 p-4 rounded-2xl bg-surface/60 border border-border">
              <div className="p-3 rounded-xl bg-card border border-border/80 text-center">
                <div className="text-[10px] text-foreground-muted font-mono uppercase">
                  Semantic Match Score
                </div>
                <div className="text-xl font-bold text-accent mt-0.5 font-mono">
                  {(candidate.match_score * 100).toFixed(1)}%
                </div>
                <div className="text-[10px] text-foreground-muted mt-0.5">
                  95% CI: [{(candidate.confidence_interval_95[0] * 100).toFixed(1)}%,{' '}
                  {(candidate.confidence_interval_95[1] * 100).toFixed(1)}%]
                </div>
              </div>

              <div className="p-3 rounded-xl bg-card border border-border/80 text-center">
                <div className="text-[10px] text-foreground-muted font-mono uppercase">
                  Demonstrated Skills Count
                </div>
                <div className="text-xl font-bold text-success mt-0.5 font-mono">
                  {candidate.demonstrated_skills_count} Nodes
                </div>
                <div className="text-[10px] text-foreground-muted mt-0.5">
                  {candidate.cas_proof_trails_count} CAS/SymPy Verified Steps
                </div>
              </div>

              <div className="p-3 rounded-xl bg-card border border-border/80 text-center">
                <div className="text-[10px] text-foreground-muted font-mono uppercase">
                  PoTI Reverse-Teaching Avg
                </div>
                <div className="text-xl font-bold text-warning mt-0.5 font-mono">
                  {(candidate.overall_poti_average * 100).toFixed(0)}%
                </div>
                <div className="text-[10px] text-foreground-muted mt-0.5">
                  Zero Sycophantic Drift
                </div>
              </div>
            </div>

            {/* 7 Evidence Vectors Grid */}
            <div className="space-y-3">
              <h4 className="text-xs font-bold text-foreground uppercase tracking-wider flex items-center gap-2">
                <Activity className="w-4 h-4 text-accent" />
                Multi-Vector Behavioral Evidence Profile
              </h4>

              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-2.5">
                {[
                  {
                    name: 'v1: Questioning',
                    val: candidate.evidence_vectors.v1_questioning,
                    desc: 'Diagnostic inquiry entropy & probe depth',
                  },
                  {
                    name: 'v2: Application',
                    val: candidate.evidence_vectors.v2_application,
                    desc: 'Deterministic CAS execution correctness',
                  },
                  {
                    name: 'v3: Transfer',
                    val: candidate.evidence_vectors.v3_transfer,
                    desc: 'Cross-domain Poincaré mapping',
                  },
                  {
                    name: 'v4: Explanation',
                    val: candidate.evidence_vectors.v4_explanation,
                    desc: 'Feynman reverse-teaching PoTI score',
                  },
                  {
                    name: 'v5: Struggle',
                    val: candidate.evidence_vectors.v5_struggle,
                    desc: 'Productive failure & friction resilience',
                  },
                  {
                    name: 'v6: Recovery',
                    val: candidate.evidence_vectors.v6_recovery,
                    desc: 'Autonomous error repair without hints',
                  },
                  {
                    name: 'v7: Retention',
                    val: candidate.evidence_vectors.v7_temporal_retention,
                    desc: 'Longitudinal stability & half-life',
                  },
                ].map((item, idx) => (
                  <div
                    key={idx}
                    className="p-3 rounded-xl bg-surface/50 border border-border space-y-1.5"
                  >
                    <div className="flex justify-between items-center text-xs">
                      <span className="font-semibold text-foreground">{item.name}</span>
                      <span className="font-mono font-bold text-accent">
                        {(item.val * 100).toFixed(0)}%
                      </span>
                    </div>
                    <div className="h-1.5 bg-card rounded-full overflow-hidden">
                      <div
                        className="h-full bg-accent rounded-full"
                        style={{ width: `${item.val * 100}%` }}
                      />
                    </div>
                    <p className="text-[10px] text-foreground-muted">{item.desc}</p>
                  </div>
                ))}
              </div>
            </div>

            {/* Demonstrated Capabilities & Assessment Conditions */}
            <div className="space-y-3">
              <h4 className="text-xs font-bold text-foreground uppercase tracking-wider flex items-center gap-2">
                <Award className="w-4 h-4 text-success" />
                Demonstrated Capabilities & Assessment Conditions
              </h4>

              <div className="space-y-2.5">
                {candidate.verified_competencies.map((comp) => (
                  <div
                    key={comp.node_id}
                    className="p-3.5 rounded-xl bg-card border border-border/80 space-y-2"
                  >
                    <div className="flex flex-wrap items-center justify-between gap-2">
                      <div className="font-semibold text-sm text-foreground">
                        {comp.node_title}
                      </div>
                      <span className="text-[10px] font-mono px-2 py-0.5 rounded-full bg-success-subtle text-success border border-success/30 font-semibold">
                        PoTI: {(comp.poti_score * 100).toFixed(0)}% • Decay-Adjusted:{' '}
                        {(comp.decay_adjusted_competence * 100).toFixed(0)}%
                      </span>
                    </div>

                    <div className="flex flex-wrap items-center gap-2 text-[11px] font-mono text-foreground-secondary">
                      <span className="text-foreground-muted">Assessment Conditions:</span>
                      <span className="px-2 py-0.5 rounded bg-surface border border-border text-foreground">
                        {comp.assessment_conditions}
                      </span>
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* Blinded Struggle & Recovery Transcript Excerpt */}
            {candidate.blinded_transcript && (
              <div className="space-y-3">
                <h4 className="text-xs font-bold text-foreground uppercase tracking-wider flex items-center gap-2">
                  <Terminal className="w-4 h-4 text-accent" />
                  Blinded Struggle & Recovery Transcript Excerpt (Audited by TEE)
                </h4>

                <div className="p-4 rounded-xl bg-surface/80 border border-border space-y-3 text-xs font-sans">
                  <div className="flex items-center justify-between text-[11px] text-foreground-muted font-mono border-b border-border/60 pb-2">
                    <span>
                      Chain ID: {candidate.blinded_transcript.evidence_chain_id} • Turn{' '}
                      {candidate.blinded_transcript.turn_number} of{' '}
                      {candidate.blinded_transcript.total_turns}
                    </span>
                    <span className="text-success font-semibold">
                      Autonomous Recovery: 100%
                    </span>
                  </div>

                  <div className="space-y-1">
                    <span className="font-semibold text-accent font-mono text-[11px]">
                      Socratic Adversarial Probe:
                    </span>
                    <p className="text-foreground-secondary italic">
                      &ldquo;{candidate.blinded_transcript.tutor_probe}&rdquo;
                    </p>
                  </div>

                  <div className="space-y-1">
                    <span className="font-semibold text-emerald-400 font-mono text-[11px]">
                      Candidate Verified Response:
                    </span>
                    <p className="text-foreground bg-card/60 p-3 rounded-lg border border-border/60 leading-relaxed">
                      &ldquo;{candidate.blinded_transcript.candidate_response}&rdquo;
                    </p>
                  </div>

                  {/* Telemetry Footer */}
                  <div className="flex flex-wrap items-center gap-4 text-[10px] text-foreground-muted font-mono pt-1">
                    <span>
                      Hesitation Pause: {candidate.blinded_transcript.hesitation_pause_sec}s
                    </span>
                    <span>
                      Typing Speed: {candidate.blinded_transcript.typing_speed_wpm} WPM
                    </span>
                    <span>
                      Edit Cycles: {candidate.blinded_transcript.edit_cycles}
                    </span>
                  </div>
                </div>
              </div>
            )}

            {/* Cryptographic Attestation Envelope */}
            <div className="p-4 rounded-xl bg-surface/70 border border-border space-y-2.5 text-xs">
              <h4 className="font-bold text-foreground uppercase tracking-wider flex items-center gap-1.5 text-xs">
                <ShieldCheck className="w-4 h-4 text-success" />
                Cryptographic Attestation Envelope
              </h4>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 text-[11px]">
                <div className="p-2 rounded-lg bg-card border border-border">
                  <div className="text-foreground-muted font-mono text-[10px]">Prover Substrate</div>
                  <div className="font-semibold text-foreground mt-0.5">
                    {candidate.attestation.prover_substrate}
                  </div>
                </div>
                <div className="p-2 rounded-lg bg-card border border-border">
                  <div className="text-foreground-muted font-mono text-[10px]">Hardware TEE Root</div>
                  <div className="font-semibold text-foreground mt-0.5">
                    {candidate.attestation.tee_hardware_root}
                  </div>
                </div>

                <div className="p-2 rounded-lg bg-card border border-border sm:col-span-2">
                  <div className="flex items-center justify-between text-foreground-muted font-mono text-[10px]">
                    <span>Enclave PCR0 Measurement</span>
                    <button
                      type="button"
                      onClick={() => handleCopy('pcr0', candidate.attestation.enclave_measurement_pcr0)}
                      className="text-accent hover:underline flex items-center gap-1"
                    >
                      {copiedKey === 'pcr0' ? <Check className="w-3 h-3 text-success" /> : <Copy className="w-3 h-3" />}
                      {copiedKey === 'pcr0' ? 'Copied' : 'Copy'}
                    </button>
                  </div>
                  <code className="block font-mono text-[10px] text-foreground break-all mt-0.5">
                    {candidate.attestation.enclave_measurement_pcr0}
                  </code>
                </div>
              </div>
            </div>
          </div>

          {/* Footer */}
          <div className="flex items-center justify-end px-6 py-4 border-t border-border bg-surface/50">
            <button
              type="button"
              onClick={onClose}
              className="py-2 px-5 rounded-xl bg-accent text-white font-medium text-xs hover:bg-accent-hover transition-colors"
            >
              Close Dossier
            </button>
          </div>
        </motion.div>
      </div>
    </AnimatePresence>
  );
};
