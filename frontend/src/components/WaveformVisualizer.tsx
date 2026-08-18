'use client';

import React, { useState, useEffect, useRef } from 'react';
import { motion } from 'framer-motion';
import { Play, Pause, Volume2, RotateCcw } from 'lucide-react';
import { formatTime } from '../lib/utils';

interface WaveformVisualizerProps {
  totalDuration?: number;
  onStateChange?: (isPlaying: boolean) => void;
  className?: string;
}

export const WaveformVisualizer: React.FC<WaveformVisualizerProps> = ({
  totalDuration = 48,
  onStateChange,
  className = '',
}) => {
  const [isPlaying, setIsPlaying] = useState<boolean>(false);
  const [currentTime, setCurrentTime] = useState<number>(0);
  const [playbackSpeed, setPlaybackSpeed] = useState<number>(1.0);
  const timerRef = useRef<NodeJS.Timeout | null>(null);

  const barCount = 16;
  const speeds = [0.75, 1.0, 1.25, 1.5];

  useEffect(() => {
    if (isPlaying) {
      timerRef.current = setInterval(() => {
        setCurrentTime((prev) => {
          if (prev >= totalDuration) {
            setIsPlaying(false);
            if (onStateChange) onStateChange(false);
            return 0;
          }
          return Math.min(totalDuration, prev + 0.1 * playbackSpeed);
        });
      }, 100);
    } else {
      if (timerRef.current) clearInterval(timerRef.current);
    }

    return () => {
      if (timerRef.current) clearInterval(timerRef.current);
    };
  }, [isPlaying, playbackSpeed, totalDuration, onStateChange]);

  const togglePlay = () => {
    const nextState = !isPlaying;
    setIsPlaying(nextState);
    if (onStateChange) onStateChange(nextState);
  };

  const handleSpeedCycle = () => {
    const nextIdx = (speeds.indexOf(playbackSpeed) + 1) % speeds.length;
    setPlaybackSpeed(speeds[nextIdx]);
  };

  const handleReset = () => {
    setCurrentTime(0);
    setIsPlaying(false);
    if (onStateChange) onStateChange(false);
  };

  return (
    <div
      className={`flex flex-wrap items-center gap-3 px-3 py-2 rounded-xl bg-card border border-border/80 text-foreground text-xs glass ${className}`}
    >
      {/* Play/Pause Button */}
      <motion.button
        type="button"
        whileTap={{ scale: 0.9 }}
        onClick={togglePlay}
        className="w-8 h-8 rounded-lg bg-accent text-white flex items-center justify-center shadow-subtle hover:bg-accent-hover transition-colors"
        aria-label={isPlaying ? 'Pause AI voice' : 'Play AI voice'}
      >
        {isPlaying ? <Pause className="w-4 h-4" /> : <Volume2 className="w-4 h-4" />}
      </motion.button>

      {/* 16-Bar Animated Waveform */}
      <div className="flex items-center gap-[2.5px] h-7 px-1.5 py-1 bg-surface/80 rounded-md">
        {Array.from({ length: barCount }).map((_, i) => {
          // Dynamic height formula based on index and play state
          const phase = i * 0.4 + (currentTime * 4);
          const dynamicScale = isPlaying
            ? Math.max(0.15, Math.abs(Math.sin(phase) * 0.8 + Math.cos(i * 0.2) * 0.2))
            : 0.15;

          return (
            <motion.div
              key={i}
              className={`w-[3px] rounded-full transition-all ${
                isPlaying ? 'bg-accent' : 'bg-foreground-muted/40'
              }`}
              animate={{
                height: isPlaying ? `${Math.max(4, dynamicScale * 24)}px` : '4px',
                opacity: isPlaying ? 0.9 : 0.4,
              }}
              transition={{
                duration: 0.15,
                ease: 'easeInOut',
              }}
            />
          );
        })}
      </div>

      {/* Time Indicator */}
      <div className="font-mono text-[11px] text-foreground-secondary min-w-[68px]">
        {formatTime(currentTime)} / {formatTime(totalDuration)}
      </div>

      {/* Speed Selector Badge */}
      <button
        type="button"
        onClick={handleSpeedCycle}
        className="px-2 py-0.5 text-[10px] font-mono font-medium rounded-md bg-surface hover:bg-card-hover border border-border text-foreground-secondary transition-colors"
      >
        {playbackSpeed}x
      </button>

      {/* Reset Button */}
      <button
        type="button"
        onClick={handleReset}
        title="Reset playback"
        className="p-1 rounded text-foreground-muted hover:text-foreground hover:bg-surface transition-colors"
      >
        <RotateCcw className="w-3.5 h-3.5" />
      </button>


    </div>
  );
};
