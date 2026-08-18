/**
 * src/components/feynman/FeynmanCountdownTimer.tsx
 * ================================================
 * Circular SVG Countdown Timer with Dynamic Color Shifting & Hesitation Indicator.
 *
 * Features:
 * - Hardware-accelerated SVG circle stroke-dashoffset animation
 * - Dynamic color transitions: Emerald (>50%) -> Amber (20-50%) -> Pulsing Rose (<20%)
 * - Low-time audio/visual alert (<15s remaining) with Web Audio API synthesized chime
 * - Emergency +30s extension button with penalty notice
 * - Accessible ARIA attributes for screen readers
 */

import React, { useEffect, useMemo, useRef, useState } from 'react';

interface FeynmanCountdownTimerProps {
  timeRemainingSec: number;
  timeLimitSec: number;
  isRunning: boolean;
  isPaused: boolean;
  extensionUsed: boolean;
  canExtend: boolean;
  onApplyExtension: () => void;
  onPauseToggle: () => void;
  soundEnabled?: boolean;
}

export const FeynmanCountdownTimer: React.FC<FeynmanCountdownTimerProps> = ({
  timeRemainingSec,
  timeLimitSec,
  isRunning,
  isPaused,
  extensionUsed,
  canExtend,
  onApplyExtension,
  onPauseToggle,
  soundEnabled = true
}) => {
  const [audioMuted, setAudioMuted] = useState(!soundEnabled);
  const audioCtxRef = useRef<AudioContext | null>(null);
  const lastBeepSecRef = useRef<number>(-1);

  // Synthesize short auditory tick via Web Audio API without loading external media files
  const playAlertBeep = (freq = 880, duration = 0.08) => {
    if (audioMuted || typeof window === 'undefined') return;
    try {
      if (!audioCtxRef.current) {
        const AudioContextClass = window.AudioContext || (window as any).webkitAudioContext;
        if (AudioContextClass) {
          audioCtxRef.current = new AudioContextClass();
        }
      }
      if (audioCtxRef.current && audioCtxRef.current.state === 'suspended') {
        audioCtxRef.current.resume();
      }
      if (audioCtxRef.current) {
        const ctx = audioCtxRef.current;
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = 'sine';
        osc.frequency.setValueAtTime(freq, ctx.currentTime);
        gain.gain.setValueAtTime(0.05, ctx.currentTime);
        gain.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + duration);
        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start();
        osc.stop(ctx.currentTime + duration);
      }
    } catch {
      // Ignore audio synthesis errors on unsupported browsers
    }
  };

  // Trigger auditory alert at 30s and below 10s
  useEffect(() => {
    if (isRunning && !isPaused) {
      if (timeRemainingSec === 30 && lastBeepSecRef.current !== 30) {
        lastBeepSecRef.current = 30;
        playAlertBeep(660, 0.12);
      } else if (timeRemainingSec <= 10 && timeRemainingSec > 0 && lastBeepSecRef.current !== timeRemainingSec) {
        lastBeepSecRef.current = timeRemainingSec;
        playAlertBeep(880, 0.06);
      }
    }
  }, [timeRemainingSec, isRunning, isPaused]);

  // Formatted string MM:SS
  const formattedTime = useMemo(() => {
    const mins = Math.floor(timeRemainingSec / 60);
    const secs = timeRemainingSec % 60;
    return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
  }, [timeRemainingSec]);

  // Percentage remaining calculation
  const percentage = useMemo(() => {
    if (timeLimitSec <= 0) return 0;
    return Math.max(0, Math.min(100, (timeRemainingSec / timeLimitSec) * 100));
  }, [timeRemainingSec, timeLimitSec]);

  // Dynamic status color
  const statusColor = useMemo(() => {
    if (percentage > 50) {
      return {
        stroke: '#10b981', // Emerald
        bg: 'bg-emerald-50 text-emerald-700 border-emerald-200 dark:bg-emerald-950/40 dark:text-emerald-300 dark:border-emerald-800',
        badge: 'text-emerald-600 dark:text-emerald-400'
      };
    }
    if (percentage >= 20) {
      return {
        stroke: '#f59e0b', // Amber
        bg: 'bg-amber-50 text-amber-700 border-amber-200 dark:bg-amber-950/40 dark:text-amber-300 dark:border-amber-800',
        badge: 'text-amber-600 dark:text-amber-400'
      };
    }
    return {
      stroke: '#ef4444', // Rose / Red
      bg: 'bg-rose-50 text-rose-700 border-rose-300 dark:bg-rose-950/50 dark:text-rose-300 dark:border-rose-800 animate-pulse',
      badge: 'text-rose-600 dark:text-rose-400'
    };
  }, [percentage]);

  // SVG Geometry parameters
  const size = 96;
  const strokeWidth = 7;
  const center = size / 2;
  const radius = center - strokeWidth;
  const circumference = 2 * Math.PI * radius;
  const strokeDashoffset = circumference - (percentage / 100) * circumference;

  return (
    <div
      className={`flex flex-col sm:flex-row items-center justify-between gap-4 p-4 rounded-xl border transition-all duration-300 shadow-sm ${statusColor.bg}`}
      role="region"
      aria-label="Reflection Countdown Timer"
    >
      {/* Left / Top: SVG Progress Dial & Time Text */}
      <div className="flex items-center gap-4">
        <div className="relative flex items-center justify-center">
          <svg
            width={size}
            height={size}
            className="transform -rotate-90"
            role="progressbar"
            aria-valuenow={timeRemainingSec}
            aria-valuemin={0}
            aria-valuemax={timeLimitSec}
            aria-label={`Time remaining: ${formattedTime}`}
          >
            {/* Background Track */}
            <circle
              cx={center}
              cy={center}
              r={radius}
              stroke="currentColor"
              strokeWidth={strokeWidth}
              fill="transparent"
              className="opacity-15"
            />
            {/* Animated Active Track */}
            <circle
              cx={center}
              cy={center}
              r={radius}
              stroke={statusColor.stroke}
              strokeWidth={strokeWidth}
              fill="transparent"
              strokeDasharray={circumference}
              strokeDashoffset={strokeDashoffset}
              strokeLinecap="round"
              className="transition-all duration-500 ease-linear"
            />
          </svg>

          {/* Centered Digital Display */}
          <div className="absolute inset-0 flex flex-col items-center justify-center pointer-events-none">
            <span
              className="text-xl font-bold tracking-tight font-mono leading-none"
              aria-live="polite"
              aria-atomic="true"
            >
              {formattedTime}
            </span>
            <span className="text-[10px] font-semibold uppercase tracking-wider opacity-75 mt-0.5">
              {isPaused ? 'Paused' : 'Left'}
            </span>
          </div>
        </div>

        <div className="flex flex-col">
          <div className="flex items-center gap-2">
            <span className="text-sm font-semibold tracking-wide">
              {percentage > 50 ? 'Steady Pace' : percentage >= 20 ? 'Final Minutes' : 'Time Running Out'}
            </span>
            {percentage < 20 && (
              <span className="inline-flex items-center px-1.5 py-0.5 rounded text-[10px] font-bold bg-rose-500 text-white animate-bounce">
                &lt; 20%
              </span>
            )}
          </div>
          <p className="text-xs opacity-80 mt-0.5 max-w-[200px]">
            Explain clearly without jargon. Synthesize core mechanisms.
          </p>
        </div>
      </div>

      {/* Right / Controls: Pause, Extension, Sound Toggle */}
      <div className="flex items-center gap-2 flex-wrap sm:flex-nowrap justify-end w-full sm:w-auto">
        {/* Sound Alert Toggle */}
        <button
          type="button"
          onClick={() => setAudioMuted(!audioMuted)}
          className="p-2 rounded-lg text-xs font-medium border border-black/10 dark:border-white/10 hover:bg-black/5 dark:hover:bg-white/5 transition-colors"
          title={audioMuted ? 'Unmute Audio Warning Ticks' : 'Mute Audio Warning Ticks'}
          aria-label={audioMuted ? 'Unmute countdown alerts' : 'Mute countdown alerts'}
        >
          {audioMuted ? '🔇' : '🔔'}
        </button>

        {/* Pause / Resume Button */}
        <button
          type="button"
          onClick={onPauseToggle}
          className="px-3 py-1.5 rounded-lg text-xs font-semibold border border-black/10 dark:border-white/10 hover:bg-black/5 dark:hover:bg-white/5 transition-colors flex items-center gap-1.5"
          aria-label={isPaused ? 'Resume reflection timer' : 'Pause reflection timer'}
        >
          <span>{isPaused ? '▶️' : '⏸️'}</span>
          <span>{isPaused ? 'Resume' : 'Pause'}</span>
        </button>

        {/* Emergency +30s Extension Button */}
        <button
          type="button"
          disabled={!canExtend || extensionUsed}
          onClick={onApplyExtension}
          className={`px-3 py-1.5 rounded-lg text-xs font-semibold border transition-all flex items-center gap-1.5 ${
            canExtend && !extensionUsed
              ? 'bg-white dark:bg-slate-900 text-slate-800 dark:text-slate-100 border-slate-300 dark:border-slate-700 hover:border-violet-500 hover:text-violet-600 shadow-sm cursor-pointer'
              : 'opacity-50 bg-slate-100 dark:bg-slate-800 text-slate-400 border-slate-200 dark:border-slate-800 cursor-not-allowed'
          }`}
          title={extensionUsed ? 'Extension already used for this session' : 'Add 30s (-10% stability modifier)'}
          aria-label="Add 30 seconds emergency time extension"
        >
          <span>⏳</span>
          <span>+30s {extensionUsed ? '(Used)' : '(1 Left)'}</span>
        </button>
      </div>
    </div>
  );
};
