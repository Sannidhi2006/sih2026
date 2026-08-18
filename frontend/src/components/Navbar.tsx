'use client';

import React, { useState } from 'react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { motion, AnimatePresence } from 'framer-motion';
import {
  Brain,
  Layers,
  Search,
  Zap,
  Menu,
  X,
  ShieldCheck,
  Sparkles,
  Settings,
} from 'lucide-react';
import { SettingsModal } from './SettingsModal';
import { usePopQuiz } from '../context/PopQuizContext';

export const Navbar: React.FC = () => {
  const pathname = usePathname();
  const { openPopQuiz } = usePopQuiz();
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const [isSettingsOpen, setIsSettingsOpen] = useState(false);

  const navLinks = [
    { href: '/learner', label: 'Socratic Chat', icon: Brain },
    { href: '/graph', label: 'Capability Graph', icon: Layers },
  ];

  return (
    <>
      <header className="sticky top-0 z-40 w-full border-b border-border/80 bg-background/80 backdrop-blur-xl">
        <div className="w-full px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between gap-4">
        {/* Brand Logo */}
        <Link href="/" className="flex items-center gap-2.5 shrink-0 group">
          <div className="w-9 h-9 rounded-xl bg-accent text-white flex items-center justify-center shadow-subtle group-hover:scale-105 transition-transform">
            <Brain className="w-5 h-5" />
          </div>
          <div className="flex flex-col">
            <span className="font-bold text-[17px] tracking-tight text-foreground flex items-center gap-1.5">
              Smitrace
            </span>
          </div>
        </Link>

        {/* Desktop Nav Links */}
        <nav className="hidden md:flex items-center gap-1 bg-surface/60 p-1 rounded-2xl border border-border">
          {navLinks.map((link) => {
            const Icon = link.icon;
            const isActive = pathname === link.href || (link.href === '/learner' && pathname === '/');

            return (
              <Link
                key={link.href}
                href={link.href}
                className={`flex items-center gap-2 px-3.5 py-1.5 rounded-xl text-xs font-medium transition-all ${
                  isActive
                    ? 'bg-card text-foreground font-semibold shadow-subtle border border-border/80'
                    : 'text-foreground/80 hover:text-foreground hover:bg-card/50'
                }`}
              >
                <Icon className={`w-4 h-4 ${isActive ? 'text-accent' : 'text-foreground/70 group-hover:text-foreground'}`} />
                <span>{link.label}</span>
              </Link>
            );
          })}

          <button
            type="button"
            onClick={() => openPopQuiz()}
            className="group flex items-center gap-2 px-3.5 py-1.5 rounded-xl text-xs font-medium transition-all text-foreground/80 hover:text-foreground hover:bg-card/50"
          >
            <Zap className="w-4 h-4 text-foreground/70 group-hover:text-foreground" />
            <span>Quick Pop-Quiz</span>
          </button>
        </nav>

        {/* Right Actions */}
        <div className="flex items-center gap-2.5">
          {/* Employer Search Action Button */}
          <Link
            href="/employer"
            className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-emerald-500/10 text-emerald-500 border border-emerald-500/30 hover:bg-emerald-500/20 font-medium text-xs shadow-subtle transition-colors"
          >
            <Search className="w-3.5 h-3.5" />
            <span className="hidden sm:inline">Employer Search</span>
          </Link>

          {/* Settings Button */}
          <button
            type="button"
            onClick={() => setIsSettingsOpen(true)}
            className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-surface hover:bg-card-hover border border-border text-foreground text-xs font-medium transition-colors shadow-subtle"
            aria-label="Open Settings"
          >
            <Settings className="w-4 h-4 text-accent" />
            <span className="hidden sm:inline">Settings</span>
          </button>

          {/* Mobile Menu Toggle */}
          <button
            type="button"
            onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
            className="md:hidden p-2 rounded-xl bg-surface border border-border text-foreground-secondary hover:text-foreground"
            aria-label="Toggle menu"
          >
            {mobileMenuOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
          </button>
        </div>
      </div>

      {/* Mobile Dropdown Menu */}
      <AnimatePresence>
        {mobileMenuOpen && (
          <motion.div
            initial={{ opacity: 0, height: 0 }}
            animate={{ opacity: 1, height: 'auto' }}
            exit={{ opacity: 0, height: 0 }}
            className="md:hidden border-t border-border bg-card px-4 py-3 space-y-2 shadow-card"
          >
            {navLinks.map((link) => {
              const Icon = link.icon;
              const isActive = pathname === link.href || (link.href === '/learner' && pathname === '/');

              return (
                <Link
                  key={link.href}
                  href={link.href}
                  onClick={() => setMobileMenuOpen(false)}
                  className={`flex items-center gap-3 px-3.5 py-2.5 rounded-xl text-sm font-medium ${
                    isActive
                      ? 'bg-accent/15 text-accent font-semibold'
                      : 'text-foreground hover:bg-surface'
                  }`}
                >
                  <Icon className="w-4 h-4" />
                  <span>{link.label}</span>
                </Link>
              );
            })}

            <button
              type="button"
              onClick={() => {
                setMobileMenuOpen(false);
                openPopQuiz();
              }}
              className="w-full flex items-center gap-3 px-3.5 py-2.5 rounded-xl text-sm font-medium text-foreground hover:bg-surface"
            >
              <Zap className="w-4 h-4" />
              <span>Quick Pop-Quiz</span>
            </button>
          </motion.div>
        )}
      </AnimatePresence>

      </header>

      {/* Settings Modal */}
      <SettingsModal 
        isOpen={isSettingsOpen} 
        onClose={() => setIsSettingsOpen(false)} 
      />
    </>
  );
};

export default Navbar;
