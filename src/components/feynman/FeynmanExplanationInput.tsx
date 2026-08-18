/**
 * src/components/feynman/FeynmanExplanationInput.tsx
 * ==================================================
 * Accessible Elaboration Input Surface with Live KaTeX / LaTeX Formula Preview,
 * Word/Character Counters, and Hesitation Cadence Logging.
 *
 * Features:
 * - Auto-expanding distraction-free textarea
 * - Live math equation parser for inline `$..$` and display `$$..$$` syntax
 * - Keystroke telemetry capture (pause detection, typing cadence, backspace tracking)
 * - Keyboard shortcut (Ctrl+Enter / Cmd+Enter) for quick submission
 */

import React, { useMemo, useRef, useEffect, useState } from 'react';

interface FeynmanExplanationInputProps {
  value: string;
  onChange: (text: string) => void;
  onKeyDownRecord?: (key: string) => void;
  onSubmitShortcut?: () => void;
  promptText: string | null;
  conceptName: string | null;
  disabled?: boolean;
}

export const FeynmanExplanationInput: React.FC<FeynmanExplanationInputProps> = ({
  value,
  onChange,
  onKeyDownRecord,
  onSubmitShortcut,
  promptText,
  conceptName,
  disabled = false
}) => {
  const textareaRef = useRef<HTMLTextAreaElement | null>(null);
  const [showMathPreview, setShowMathPreview] = useState(false);

  // Auto-resize textarea height based on content
  useEffect(() => {
    if (textareaRef.current) {
      textareaRef.current.style.height = 'auto';
      textareaRef.current.style.height = `${Math.max(140, textareaRef.current.scrollHeight)}px`;
    }
  }, [value]);

  // Handle keyboard events (telemetry & shortcuts)
  const handleKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (onKeyDownRecord) {
      onKeyDownRecord(e.key);
    }

    // Ctrl+Enter or Cmd+Enter to submit
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
      e.preventDefault();
      if (onSubmitShortcut && value.trim().length >= 10) {
        onSubmitShortcut();
      }
    }
  };

  // Word and character counts
  const { wordCount, charCount, hasMath } = useMemo(() => {
    const trimmed = value.trim();
    const words = trimmed ? trimmed.split(/\s+/).filter(Boolean) : [];
    const containsMath = /\$[^$]+\$|\$\$[^$]+\$\$/g.test(value);
    return {
      wordCount: words.length,
      charCount: value.length,
      hasMath: containsMath
    };
  }, [value]);

  // Parse math segments for live preview without requiring external heavyweight KaTeX scripts
  const formattedMathPreview = useMemo(() => {
    if (!hasMath) return null;

    // Segment text by math tokens: $$..$$ (block) and $..$ (inline)
    const parts = value.split(/(\$\$[\s\S]*?\$\$|\$[^\$\n]+\$)/g);

    return parts.map((part, idx) => {
      if (part.startsWith('$$') && part.endsWith('$$')) {
        const mathContent = part.slice(2, -2).trim();
        return (
          <div
            key={idx}
            className="my-2 p-2 rounded bg-violet-50/80 dark:bg-violet-950/40 border border-violet-200 dark:border-violet-800 text-center font-mono text-sm text-violet-900 dark:text-violet-200 overflow-x-auto"
          >
            {mathContent}
          </div>
        );
      }
      if (part.startsWith('$') && part.endsWith('$')) {
        const mathContent = part.slice(1, -1).trim();
        return (
          <span
            key={idx}
            className="px-1.5 py-0.5 mx-0.5 rounded bg-violet-100/70 dark:bg-violet-900/50 font-mono text-xs text-violet-800 dark:text-violet-300 border border-violet-300 dark:border-violet-700"
          >
            {mathContent}
          </span>
        );
      }
      return <span key={idx}>{part}</span>;
    });
  }, [value, hasMath]);

  return (
    <div className="flex flex-col gap-3">
      {/* Prompt Banner */}
      {promptText && (
        <div className="p-3.5 rounded-xl bg-violet-50 dark:bg-violet-950/30 border border-violet-200/80 dark:border-violet-800/60 flex items-start gap-3">
          <span className="text-xl leading-none select-none">💡</span>
          <div className="flex-1">
            <span className="text-xs font-bold uppercase tracking-wider text-violet-800 dark:text-violet-300">
              Teaching Challenge Prompt
            </span>
            <p className="text-sm font-medium text-slate-800 dark:text-slate-200 mt-0.5 leading-relaxed">
              "{promptText}"
            </p>
          </div>
        </div>
      )}

      {/* Main Textarea Container */}
      <div className="relative rounded-xl border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-900 shadow-sm focus-within:border-violet-500 focus-within:ring-2 focus-within:ring-violet-500/20 transition-all">
        <label htmlFor="feynman-explanation-textarea" className="sr-only">
          Your Feynman Explanation for {conceptName || 'this concept'}
        </label>

        <textarea
          id="feynman-explanation-textarea"
          ref={textareaRef}
          value={value}
          onChange={(e) => onChange(e.target.value)}
          onKeyDown={handleKeyDown}
          disabled={disabled}
          placeholder="Explain in plain words as if teaching someone new. Use analogies, causal steps, or $LaTeX$ formulas..."
          className="w-full p-4 min-h-[140px] max-h-[360px] text-sm md:text-base leading-relaxed bg-transparent text-slate-900 dark:text-slate-100 placeholder-slate-400 dark:placeholder-slate-500 resize-y outline-none font-sans"
          rows={5}
        />

        {/* Input Bar Footer: Counters & Math Toggle */}
        <div className="flex items-center justify-between px-4 py-2.5 border-t border-slate-100 dark:border-slate-800 bg-slate-50/70 dark:bg-slate-900/70 rounded-b-xl text-xs text-slate-500 dark:text-slate-400">
          <div className="flex items-center gap-3">
            <span>
              <strong className="text-slate-700 dark:text-slate-200">{wordCount}</strong> {wordCount === 1 ? 'word' : 'words'}
            </span>
            <span>•</span>
            <span>
              <strong className="text-slate-700 dark:text-slate-200">{charCount}</strong> chars
            </span>
            {hasMath && (
              <>
                <span>•</span>
                <span className="text-violet-600 dark:text-violet-400 font-medium flex items-center gap-1">
                  <span>📐</span> Math syntax detected
                </span>
              </>
            )}
          </div>

          <div className="flex items-center gap-2">
            {hasMath && (
              <button
                type="button"
                onClick={() => setShowMathPreview(!showMathPreview)}
                className="px-2 py-1 rounded text-[11px] font-semibold text-violet-600 dark:text-violet-300 hover:bg-violet-100 dark:hover:bg-violet-900/40 transition-colors"
                aria-pressed={showMathPreview}
              >
                {showMathPreview ? 'Hide Math Preview' : 'Show Math Preview'}
              </button>
            )}
            <span className="hidden sm:inline opacity-60 text-[11px]">
              Ctrl+Enter to submit
            </span>
          </div>
        </div>
      </div>

      {/* Live Math / Formula Preview Card */}
      {showMathPreview && hasMath && (
        <div className="p-3 rounded-lg border border-violet-200 dark:border-violet-800 bg-white dark:bg-slate-900 shadow-sm text-sm text-slate-800 dark:text-slate-200">
          <div className="text-xs font-semibold text-violet-700 dark:text-violet-300 mb-1 flex items-center gap-1">
            <span>🔍</span> Formula Preview:
          </div>
          <div className="whitespace-pre-wrap leading-relaxed">{formattedMathPreview}</div>
        </div>
      )}
    </div>
  );
};
