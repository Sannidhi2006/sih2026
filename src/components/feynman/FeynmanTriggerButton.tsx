/**
 * src/components/feynman/FeynmanTriggerButton.tsx
 * ===============================================
 * Reusable Trigger Button with Multi-Surface Variants for:
 * 1. Concept Card (with optional decay indicator & duration quick-menu)
 * 2. Retention Decay Dashboard (table row & sprint triggers)
 * 3. Socratic Session Toolbar (header action button)
 * 4. Compact Icon (mobile & list view)
 */

import React, { useState, useRef, useEffect } from 'react';
import { feynmanStore } from '../../store/feynmanStore';
import { FeynmanDuration, FeynmanTriggerSource } from '../../types/feynman';

export interface FeynmanTriggerButtonProps {
  conceptId: string;
  conceptName: string;
  retentionScore?: number; // 0.0 to 1.0 (e.g. 0.65 = 65% retention)
  triggerSource?: FeynmanTriggerSource;
  defaultDuration?: FeynmanDuration;
  bloomLevel?: number;
  variant?: 'concept_card' | 'retention_dashboard' | 'session_toolbar' | 'compact_icon';
  className?: string;
}

export const FeynmanTriggerButton: React.FC<FeynmanTriggerButtonProps> = ({
  conceptId,
  conceptName,
  retentionScore,
  triggerSource = 'concept_card',
  defaultDuration = 180,
  bloomLevel = 3,
  variant = 'concept_card',
  className = ''
}) => {
  const [dropdownOpen, setDropdownOpen] = useState(false);
  const dropdownRef = useRef<HTMLDivElement | null>(null);

  // Close dropdown on outside click
  useEffect(() => {
    const handleClickOutside = (event: MouseEvent) => {
      if (dropdownRef.current && !dropdownRef.current.contains(event.target as Node)) {
        setDropdownOpen(false);
      }
    };
    if (dropdownOpen) {
      document.addEventListener('mousedown', handleClickOutside);
    }
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, [dropdownOpen]);

  const handleTrigger = (duration: FeynmanDuration = defaultDuration) => {
    setDropdownOpen(false);
    feynmanStore.openSessionModal(conceptId, conceptName, triggerSource, duration, bloomLevel);
  };

  const isDecaying = retentionScore !== undefined && retentionScore < 0.75;

  // ----------------------------------------------------
  // Variant 1: Compact Icon (for mobile or dense lists)
  // ----------------------------------------------------
  if (variant === 'compact_icon') {
    return (
      <button
        type="button"
        onClick={() => handleTrigger(defaultDuration)}
        className={`w-8 h-8 rounded-lg flex items-center justify-center text-sm font-bold transition-all ${
          isDecaying
            ? 'bg-amber-100 text-amber-800 hover:bg-amber-200 border border-amber-300 dark:bg-amber-950/60 dark:text-amber-300 dark:border-amber-700 animate-pulse'
            : 'bg-violet-50 text-violet-700 hover:bg-violet-100 border border-violet-200 dark:bg-violet-950/50 dark:text-violet-300 dark:border-violet-800'
        } ${className}`}
        title={`Start Timed Feynman Reflection for ${conceptName}`}
        aria-label={`Start Timed Feynman Reflection for ${conceptName}`}
      >
        🧠
      </button>
    );
  }

  // ----------------------------------------------------
  // Variant 2: Socratic Session Toolbar (Header Pinned)
  // ----------------------------------------------------
  if (variant === 'session_toolbar') {
    return (
      <button
        type="button"
        onClick={() => handleTrigger(defaultDuration)}
        className={`px-3 py-1.5 rounded-lg text-xs font-bold transition-all flex items-center gap-1.5 shadow-sm border ${
          isDecaying
            ? 'bg-amber-500 hover:bg-amber-600 text-white border-amber-600 ring-2 ring-amber-400/30'
            : 'bg-violet-600 hover:bg-violet-700 text-white border-violet-700 shadow-violet-500/20'
        } ${className}`}
        title="Switch to Timed Reverse-Teaching mode"
        aria-label="Launch Timed Feynman Challenge"
      >
        <span>⚡</span>
        <span className="hidden sm:inline">Feynman Challenge</span>
        <span className="sm:hidden">Feynman</span>
      </button>
    );
  }

  // ----------------------------------------------------
  // Variant 3: Retention Decay Dashboard (Ledger Row)
  // ----------------------------------------------------
  if (variant === 'retention_dashboard') {
    return (
      <button
        type="button"
        onClick={() => handleTrigger(defaultDuration)}
        className={`px-3 py-1.5 rounded-lg text-xs font-semibold transition-all flex items-center gap-1.5 border ${
          isDecaying
            ? 'bg-amber-50 dark:bg-amber-950/40 text-amber-800 dark:text-amber-300 border-amber-300 dark:border-amber-700 hover:bg-amber-100 dark:hover:bg-amber-900/60 font-bold'
            : 'bg-slate-50 dark:bg-slate-800 text-slate-700 dark:text-slate-200 border-slate-200 dark:border-slate-700 hover:bg-violet-50 hover:text-violet-700 hover:border-violet-300'
        } ${className}`}
        title="Reinforce decaying concept with explicit reflection"
        aria-label={`Start reflection for ${conceptName}`}
      >
        <span>🧠</span>
        <span>Reflect ({Math.round(defaultDuration / 60)}m)</span>
      </button>
    );
  }

  // ----------------------------------------------------
  // Variant 4: Concept Card (Default with Quick Duration Menu)
  // ----------------------------------------------------
  return (
    <div className={`relative inline-flex items-center rounded-xl shadow-sm ${className}`} ref={dropdownRef}>
      {/* Primary Action Button */}
      <button
        type="button"
        onClick={() => handleTrigger(defaultDuration)}
        className={`px-3.5 py-2 rounded-l-xl text-xs font-bold transition-all flex items-center gap-2 border border-r-0 cursor-pointer ${
          isDecaying
            ? 'bg-amber-500 hover:bg-amber-600 text-white border-amber-600 shadow-sm ring-1 ring-amber-400/40'
            : 'bg-violet-600 hover:bg-violet-700 text-white border-violet-700 shadow-violet-500/20'
        }`}
        aria-label={`Start Timed Feynman Reflection for ${conceptName}`}
      >
        <span>🧠</span>
        <span>Timed Feynman ({Math.round(defaultDuration / 60)}m)</span>
        {isDecaying && (
          <span className="px-1.5 py-0.2 text-[10px] bg-white/20 rounded font-extrabold uppercase tracking-wide">
            Decay
          </span>
        )}
      </button>

      {/* Quick Duration Dropdown Toggle */}
      <button
        type="button"
        onClick={() => setDropdownOpen(!dropdownOpen)}
        className={`px-2 py-2 rounded-r-xl text-xs font-bold transition-all border border-l border-white/20 cursor-pointer ${
          isDecaying
            ? 'bg-amber-600 hover:bg-amber-700 text-white border-amber-600'
            : 'bg-violet-700 hover:bg-violet-800 text-white border-violet-700'
        }`}
        aria-expanded={dropdownOpen}
        aria-haspopup="true"
        aria-label="Select reflection duration"
      >
        ▼
      </button>

      {/* Dropdown Menu */}
      {dropdownOpen && (
        <div className="absolute right-0 top-full mt-1.5 w-44 rounded-xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-xl py-1.5 z-30 animate-fadeIn">
          <div className="px-3 py-1 text-[10px] font-bold uppercase tracking-wider text-slate-400 dark:text-slate-500 border-b border-slate-100 dark:border-slate-800">
            Select Duration
          </div>
          <button
            type="button"
            onClick={() => handleTrigger(60)}
            className="w-full px-3 py-2 text-left text-xs font-semibold text-slate-700 dark:text-slate-200 hover:bg-violet-50 dark:hover:bg-violet-950/50 hover:text-violet-700 flex items-center justify-between"
          >
            <span>⚡ 1 min Express</span>
            <span className="text-[10px] opacity-60">60s</span>
          </button>
          <button
            type="button"
            onClick={() => handleTrigger(180)}
            className="w-full px-3 py-2 text-left text-xs font-semibold text-slate-700 dark:text-slate-200 hover:bg-violet-50 dark:hover:bg-violet-950/50 hover:text-violet-700 flex items-center justify-between"
          >
            <span>🎯 3 min Standard</span>
            <span className="text-[10px] opacity-60">180s</span>
          </button>
          <button
            type="button"
            onClick={() => handleTrigger(300)}
            className="w-full px-3 py-2 text-left text-xs font-semibold text-slate-700 dark:text-slate-200 hover:bg-violet-50 dark:hover:bg-violet-950/50 hover:text-violet-700 flex items-center justify-between"
          >
            <span>🔬 5 min Deep</span>
            <span className="text-[10px] opacity-60">300s</span>
          </button>
        </div>
      )}
    </div>
  );
};
