'use client';

import React, { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { useTheme } from 'next-themes';
import {
  X,
  Settings,
  Palette,
  User,
  Sliders,
  Sun,
  Moon,
  Sparkles,
  Check,
  Bell,
  Shield,
  LogOut
} from 'lucide-react';

const THEMES = [
  { id: 'light', name: 'Slate Light', icon: Sun, color: '#f8fafc', textColor: '#0f172a' },
  { id: 'dark', name: 'Obsidian Dark', icon: Moon, color: '#0a0d14', textColor: '#f1f5f9' },
  { id: 'solarized', name: 'Solarized Teal', icon: Palette, color: '#002b36', textColor: '#fdf6e3' },
  { id: 'tokyo-night', name: 'Tokyo Night', icon: Sparkles, color: '#1a1b26', textColor: '#c0caf5' },
];

interface SettingsModalProps {
  isOpen: boolean;
  onClose: () => void;
}

export const SettingsModal: React.FC<SettingsModalProps> = ({ isOpen, onClose }) => {
  const [activeTab, setActiveTab] = useState<'general' | 'appearance' | 'account'>('appearance');
  const { theme, setTheme } = useTheme();

  return (
    <AnimatePresence>
      {isOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4">
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            onClick={onClose}
            className="fixed inset-0 bg-black/60 backdrop-blur-sm"
          />

          <motion.div
            initial={{ opacity: 0, scale: 0.95, y: 10 }}
            animate={{ opacity: 1, scale: 1, y: 0 }}
            exit={{ opacity: 0, scale: 0.95, y: 10 }}
            transition={{ type: 'spring', damping: 25, stiffness: 300 }}
            className="relative w-full max-w-3xl h-[80vh] sm:h-[600px] bg-card backdrop-blur-xl border border-border rounded-2xl shadow-2xl flex flex-col sm:flex-row z-10 overflow-hidden"
          >
            {/* Sidebar Navigation */}
            <div className="w-full sm:w-64 bg-surface/50 border-b sm:border-b-0 sm:border-r border-border flex flex-col">
              <div className="p-5 border-b border-border flex items-center gap-2">
                <div className="p-2 rounded-lg bg-accent/10 text-accent">
                  <Settings className="w-5 h-5" />
                </div>
                <h2 className="font-bold text-foreground">Settings</h2>
                
                {/* Mobile Close Button */}
                <button
                  type="button"
                  onClick={onClose}
                  className="sm:hidden ml-auto p-1.5 rounded-lg text-foreground-muted hover:text-foreground hover:bg-surface transition-colors"
                >
                  <X className="w-5 h-5" />
                </button>
              </div>

              <div className="flex-1 p-3 space-y-1 overflow-y-auto flex flex-row sm:flex-col gap-2 sm:gap-0">
                <button
                  onClick={() => setActiveTab('appearance')}
                  className={`flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-colors ${
                    activeTab === 'appearance'
                      ? 'bg-accent/15 text-accent'
                      : 'text-foreground-secondary hover:bg-surface hover:text-foreground'
                  }`}
                >
                  <Palette className="w-4 h-4 shrink-0" />
                  <span className="hidden sm:inline">Appearance</span>
                </button>
                <button
                  onClick={() => setActiveTab('general')}
                  className={`flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-colors ${
                    activeTab === 'general'
                      ? 'bg-accent/15 text-accent'
                      : 'text-foreground-secondary hover:bg-surface hover:text-foreground'
                  }`}
                >
                  <Sliders className="w-4 h-4 shrink-0" />
                  <span className="hidden sm:inline">General</span>
                </button>
                <button
                  onClick={() => setActiveTab('account')}
                  className={`flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-colors ${
                    activeTab === 'account'
                      ? 'bg-accent/15 text-accent'
                      : 'text-foreground-secondary hover:bg-surface hover:text-foreground'
                  }`}
                >
                  <User className="w-4 h-4 shrink-0" />
                  <span className="hidden sm:inline">Account</span>
                </button>
              </div>
            </div>

            {/* Main Content Area */}
            <div className="flex-1 flex flex-col h-full bg-card relative">
              {/* Desktop Close Button */}
              <button
                type="button"
                onClick={onClose}
                className="hidden sm:flex absolute top-4 right-4 p-1.5 rounded-lg text-foreground-muted hover:text-foreground hover:bg-surface transition-colors z-20"
              >
                <X className="w-5 h-5" />
              </button>

              <div className="flex-1 overflow-y-auto p-6 sm:p-8">
                {activeTab === 'appearance' && (
                  <div className="space-y-6 animate-in fade-in slide-in-from-bottom-2 duration-300">
                    <div>
                      <h3 className="text-lg font-bold text-foreground mb-1">Appearance</h3>
                      <p className="text-sm text-foreground-secondary">
                        Customize the visual theme of the Socratic Engine interface.
                      </p>
                    </div>

                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 pt-2">
                      {THEMES.map((t) => {
                        const IconComponent = t.icon;
                        const isSelected = theme === t.id;
                        return (
                          <button
                            key={t.id}
                            onClick={() => setTheme(t.id)}
                            className={`flex flex-col gap-3 p-4 rounded-xl border text-left transition-all ${
                              isSelected
                                ? 'border-accent bg-accent/5 ring-1 ring-accent/50'
                                : 'border-border bg-surface hover:border-accent/50'
                            }`}
                          >
                            <div className="flex items-center justify-between w-full">
                              <div className="flex items-center gap-2">
                                <IconComponent className={`w-5 h-5 ${isSelected ? 'text-accent' : 'text-foreground-secondary'}`} />
                                <span className={`font-semibold text-sm ${isSelected ? 'text-accent' : 'text-foreground'}`}>
                                  {t.name}
                                </span>
                              </div>
                              {isSelected && <Check className="w-4 h-4 text-accent" />}
                            </div>
                            
                            <div className="w-full h-24 rounded-lg border border-border flex items-center justify-center shadow-sm relative overflow-hidden">
                              <div className="absolute inset-0" style={{ backgroundColor: t.color }} />
                              <div 
                                className="w-3/4 h-12 rounded shadow-sm border border-black/10 flex items-center px-3 gap-2"
                                style={{ backgroundColor: t.id === 'light' || t.id === 'solarized' ? 'rgba(255,255,255,0.7)' : 'rgba(0,0,0,0.3)' }}
                              >
                                <div className="w-4 h-4 rounded-full" style={{ backgroundColor: t.textColor, opacity: 0.2 }} />
                                <div className="flex-1 space-y-1.5">
                                  <div className="h-1.5 rounded w-full" style={{ backgroundColor: t.textColor, opacity: 0.3 }} />
                                  <div className="h-1.5 rounded w-2/3" style={{ backgroundColor: t.textColor, opacity: 0.15 }} />
                                </div>
                              </div>
                            </div>
                          </button>
                        );
                      })}
                    </div>
                  </div>
                )}

                {activeTab === 'general' && (
                  <div className="space-y-6 animate-in fade-in slide-in-from-bottom-2 duration-300">
                    <div>
                      <h3 className="text-lg font-bold text-foreground mb-1">General Settings</h3>
                      <p className="text-sm text-foreground-secondary">
                        Manage your application preferences and behavior.
                      </p>
                    </div>

                    <div className="space-y-4 pt-2">
                      <div className="flex items-center justify-between p-4 rounded-xl bg-surface border border-border">
                        <div className="flex gap-3">
                          <Bell className="w-5 h-5 text-foreground-secondary mt-0.5" />
                          <div>
                            <div className="font-semibold text-sm text-foreground">Notifications</div>
                            <div className="text-xs text-foreground-muted">Enable push notifications for session reminders</div>
                          </div>
                        </div>
                        <div className="w-10 h-6 bg-accent rounded-full relative cursor-pointer">
                          <div className="absolute right-1 top-1 w-4 h-4 bg-white rounded-full" />
                        </div>
                      </div>

                      <div className="flex items-center justify-between p-4 rounded-xl bg-surface border border-border">
                        <div className="flex gap-3">
                          <Shield className="w-5 h-5 text-foreground-secondary mt-0.5" />
                          <div>
                            <div className="font-semibold text-sm text-foreground">Privacy Mode</div>
                            <div className="text-xs text-foreground-muted">Hide graph telemetry from public employer search</div>
                          </div>
                        </div>
                        <div className="w-10 h-6 bg-surface-hover border border-border rounded-full relative cursor-pointer">
                          <div className="absolute left-1 top-1 w-4 h-4 bg-foreground-muted rounded-full" />
                        </div>
                      </div>
                    </div>
                  </div>
                )}

                {activeTab === 'account' && (
                  <div className="space-y-6 animate-in fade-in slide-in-from-bottom-2 duration-300">
                    <div>
                      <h3 className="text-lg font-bold text-foreground mb-1">Account Management</h3>
                      <p className="text-sm text-foreground-secondary">
                        Sign in to sync your verified capability graph across devices.
                      </p>
                    </div>

                    <div className="p-6 rounded-xl border border-border bg-surface flex flex-col items-center justify-center text-center space-y-4">
                      <div className="w-16 h-16 rounded-full bg-accent/10 flex items-center justify-center mb-2">
                        <User className="w-8 h-8 text-accent" />
                      </div>
                      <h4 className="font-bold text-foreground text-lg">You are not signed in</h4>
                      <p className="text-sm text-foreground-secondary max-w-sm">
                        Create an account or sign in to permanently store your STARK proofs and Evidence Vectors.
                      </p>
                      
                      <div className="flex gap-3 pt-4 w-full sm:w-auto">
                        <button className="flex-1 sm:flex-none px-6 py-2.5 rounded-xl bg-accent text-white font-medium text-sm hover:bg-accent-hover transition-colors shadow-subtle">
                          Sign In
                        </button>
                        <button className="flex-1 sm:flex-none px-6 py-2.5 rounded-xl bg-surface border border-border text-foreground font-medium text-sm hover:bg-card-hover transition-colors">
                          Create Account
                        </button>
                      </div>
                    </div>

                    <div className="pt-4 border-t border-border">
                      <button className="flex items-center gap-2 text-danger text-sm font-medium hover:underline p-2 -ml-2 rounded-lg hover:bg-danger/10 transition-colors">
                        <LogOut className="w-4 h-4" />
                        Sign Out (Disabled)
                      </button>
                    </div>
                  </div>
                )}
              </div>
            </div>
          </motion.div>
        </div>
      )}
    </AnimatePresence>
  );
};
