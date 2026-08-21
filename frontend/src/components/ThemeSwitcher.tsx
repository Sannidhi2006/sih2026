'use client';

import React, { useState, useRef, useEffect } from 'react';
import { useTheme } from 'next-themes';
import { motion, AnimatePresence } from 'framer-motion';
import { Sun, Moon, Palette, Check, Sparkles } from 'lucide-react';

const THEMES = [
  { id: 'light', name: 'Slate Light', icon: Sun, color: '#f8fafc', textColor: '#0f172a' },
  { id: 'dark', name: 'Obsidian Dark', icon: Moon, color: '#0a0d14', textColor: '#f1f5f9' },
  { id: 'solarized', name: 'Solarized Teal', icon: Palette, color: '#002b36', textColor: '#fdf6e3' },
  { id: 'tokyo-night', name: 'Tokyo Night', icon: Sparkles, color: '#1a1b26', textColor: '#c0caf5' },
];

export const ThemeSwitcher: React.FC = () => {
  const { theme, setTheme } = useTheme();
  const [isOpen, setIsOpen] = useState(false);
  const dropdownRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const handleClickOutside = (event: MouseEvent) => {
      if (dropdownRef.current && !dropdownRef.current.contains(event.target as Node)) {
        setIsOpen(false);
      }
    };
    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);

  const currentTheme = THEMES.find((t) => t.id === theme) || THEMES[1];
  const IconComponent = currentTheme.icon;

  return (
    <div className="relative" ref={dropdownRef}>
      <button
        type="button"
        onClick={() => setIsOpen(!isOpen)}
        className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-surface hover:bg-card-hover border border-border text-foreground text-xs font-medium transition-colors shadow-subtle"
        aria-label="Switch visual theme"
      >
        <IconComponent className="w-3.5 h-3.5 text-accent" />
        <span className="hidden sm:inline">{currentTheme.name}</span>
      </button>

      <AnimatePresence>
        {isOpen && (
          <motion.div
            initial={{ opacity: 0, y: 8, scale: 0.95 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            exit={{ opacity: 0, y: 8, scale: 0.95 }}
            transition={{ duration: 0.15 }}
            className="absolute right-0 mt-2 w-48 p-1.5 rounded-2xl bg-card border border-border shadow-card z-50 glass"
          >
            <div className="text-[10px] font-mono text-foreground-muted px-2 py-1 uppercase tracking-wider font-semibold">
              Curated Theme
            </div>
            {THEMES.map((t) => {
              const ItemIcon = t.icon;
              const isSelected = theme === t.id;
              return (
                <button
                  key={t.id}
                  type="button"
                  onClick={() => {
                    setTheme(t.id);
                    setIsOpen(false);
                  }}
                  className={`w-full flex items-center justify-between px-2.5 py-2 rounded-xl text-xs transition-colors ${
                    isSelected
                      ? 'bg-accent/15 text-accent font-semibold'
                      : 'text-foreground hover:bg-surface'
                  }`}
                >
                  <div className="flex items-center gap-2">
                    <span
                      className="w-3 h-3 rounded-full border border-white/20 inline-block shrink-0 shadow-sm"
                      style={{ backgroundColor: t.color }}
                    />
                    <span>{t.name}</span>
                  </div>
                  {isSelected && <Check className="w-3.5 h-3.5 text-accent" />}
                </button>
              );
            })}
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
};

export default ThemeSwitcher;
