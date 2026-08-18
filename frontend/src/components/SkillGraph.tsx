'use client';

import React, { useState, useMemo } from 'react';
import { motion } from 'framer-motion';
import {
  Search,
  Award,
  Layers,
  Sparkles,
  Zap,
  Filter,
  CheckCircle2,
  Clock,
  Lock,
  ZoomIn,
  ZoomOut,
  RotateCcw,
} from 'lucide-react';
import { SkillNode, SkillGraphEdge } from '../types/graph';
import { MOCK_SKILL_NODES, MOCK_SKILL_EDGES } from '../data/mockSkillGraph';
import { NodeDetailModal } from './NodeDetailModal';

interface SkillGraphProps {
  nodes?: SkillNode[];
  edges?: SkillGraphEdge[];
  onLaunchFeynman?: (nodeId: string, nodeTitle: string) => void;
  onTriggerDecayQuiz?: (nodeId: string) => void;
}

const CATEGORY_COLORS: Record<string, { bg: string; border: string; text: string; dot: string }> = {
  Foundations: {
    bg: 'bg-blue-500/10',
    border: 'border-blue-500/40',
    text: 'text-blue-500 dark:text-blue-400',
    dot: '#3b82f6',
  },
  Cryptography: {
    bg: 'bg-purple-500/10',
    border: 'border-purple-500/40',
    text: 'text-purple-500 dark:text-purple-400',
    dot: '#a855f7',
  },
  'Cognitive Systems': {
    bg: 'bg-cyan-500/10',
    border: 'border-cyan-500/40',
    text: 'text-cyan-500 dark:text-cyan-400',
    dot: '#06b6d4',
  },
  'Software Eng': {
    bg: 'bg-emerald-500/10',
    border: 'border-emerald-500/40',
    text: 'text-emerald-500 dark:text-emerald-400',
    dot: '#10b981',
  },
  'Machine Learning': {
    bg: 'bg-amber-500/10',
    border: 'border-amber-500/40',
    text: 'text-amber-500 dark:text-amber-400',
    dot: '#f59e0b',
  },
  Mathematics: {
    bg: 'bg-rose-500/10',
    border: 'border-rose-500/40',
    text: 'text-rose-500 dark:text-rose-400',
    dot: '#f43f5e',
  },
};

export const SkillGraph: React.FC<SkillGraphProps> = ({
  nodes = MOCK_SKILL_NODES,
  edges = MOCK_SKILL_EDGES,
  onLaunchFeynman,
  onTriggerDecayQuiz,
}) => {
  const [searchQuery, setSearchQuery] = useState<string>('');
  const [selectedCategory, setSelectedCategory] = useState<string>('ALL');
  const [activeNode, setActiveNode] = useState<SkillNode | null>(null);
  const [hoveredNodeId, setHoveredNodeId] = useState<string | null>(null);
  const [zoomLevel, setZoomLevel] = useState<number>(1);

  const categories = useMemo(() => {
    const cats = Array.from(new Set(nodes.map((n) => n.category)));
    return ['ALL', ...cats];
  }, [nodes]);

  const filteredNodes = useMemo(() => {
    return nodes.filter((node) => {
      const matchesSearch =
        node.title.toLowerCase().includes(searchQuery.toLowerCase()) ||
        node.description.toLowerCase().includes(searchQuery.toLowerCase());
      const matchesCat = selectedCategory === 'ALL' || node.category === selectedCategory;
      return matchesSearch && matchesCat;
    });
  }, [nodes, searchQuery, selectedCategory]);

  const nodeMap = useMemo(() => {
    return new Map(nodes.map((n) => [n.id, n]));
  }, [nodes]);

  return (
    <div className="w-full flex flex-col space-y-4">
      {/* Controls & Search Header */}
      <div className="flex flex-wrap items-center justify-between gap-3 p-4 rounded-2xl bg-card border border-border glass-card">
        {/* Search Bar */}
        <div className="relative flex-1 min-w-[240px] max-w-md">
          <Search className="absolute left-3.5 top-1/2 -translate-y-1/2 w-4 h-4 text-foreground-muted" />
          <input
            type="text"
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            placeholder="Search capabilities, algorithms, or evidence vectors..."
            className="w-full pl-10 pr-4 py-2 rounded-xl bg-surface border border-border focus:outline-none focus:ring-2 focus:ring-accent/50 text-foreground text-xs placeholder:text-foreground-muted"
          />
        </div>

        {/* Category Filter Badges */}
        <div className="flex items-center gap-1.5 overflow-x-auto pb-1 sm:pb-0">
          {categories.map((cat) => (
            <button
              key={cat}
              type="button"
              onClick={() => setSelectedCategory(cat)}
              className={`px-3 py-1.5 rounded-xl text-xs font-medium whitespace-nowrap transition-all ${
                selectedCategory === cat
                  ? 'bg-accent text-white shadow-subtle'
                  : 'bg-surface hover:bg-card-hover text-foreground-secondary border border-border'
              }`}
            >
              {cat}
            </button>
          ))}
        </div>

        {/* Zoom Controls */}
        <div className="flex items-center gap-1 ml-auto">
          <button
            type="button"
            onClick={() => setZoomLevel((z) => Math.min(1.4, z + 0.1))}
            className="p-2 rounded-lg bg-surface hover:bg-card-hover border border-border text-foreground-secondary"
            title="Zoom in"
          >
            <ZoomIn className="w-4 h-4" />
          </button>
          <button
            type="button"
            onClick={() => setZoomLevel((z) => Math.max(0.7, z - 0.1))}
            className="p-2 rounded-lg bg-surface hover:bg-card-hover border border-border text-foreground-secondary"
            title="Zoom out"
          >
            <ZoomOut className="w-4 h-4" />
          </button>
          <button
            type="button"
            onClick={() => setZoomLevel(1)}
            className="p-2 rounded-lg bg-surface hover:bg-card-hover border border-border text-foreground-secondary"
            title="Reset view"
          >
            <RotateCcw className="w-4 h-4" />
          </button>
        </div>
      </div>

      {/* SVG DAG Visualizer Viewport */}
      <div 
        className="relative w-full h-[580px] rounded-2xl bg-card border border-border overflow-hidden shadow-card glass-card"
        onWheel={(e) => {
          if (e.deltaY < 0) {
            setZoomLevel((z) => Math.min(1.4, z + 0.1));
          } else {
            setZoomLevel((z) => Math.max(0.7, z - 0.1));
          }
        }}
      >
        {/* Background Grid Accent */}
        <div
          className="absolute inset-0 opacity-15 pointer-events-none"
          style={{
            backgroundImage: `radial-gradient(var(--text-muted) 1px, transparent 1px)`,
            backgroundSize: '24px 24px',
          }}
        />

        {/* Graph Legend Overlay */}
        <div className="absolute top-4 left-4 z-10 flex flex-col gap-1.5 p-3 rounded-xl bg-card/90 border border-border backdrop-blur-md text-[11px] shadow-subtle">
          <span className="font-semibold text-foreground">Mastery Legend</span>
          <div className="flex items-center gap-2 text-foreground-secondary">
            <span className="w-2.5 h-2.5 rounded-full bg-emerald-500 inline-block shadow-sm" />
            <span>Demonstrated Competence</span>
          </div>
          <div className="flex items-center gap-2 text-foreground-secondary">
            <span className="w-2.5 h-2.5 rounded-full bg-amber-500 inline-block shadow-sm" />
            <span>Decay Warning (Recall Due)</span>
          </div>
          <div className="flex items-center gap-2 text-foreground-secondary">
            <span className="w-2.5 h-2.5 rounded-full bg-sky-500 inline-block shadow-sm" />
            <span>In Progress</span>
          </div>
        </div>

        {/* Scalable Container */}
        <motion.div
          drag
          dragConstraints={{ left: -500, right: 500, top: -400, bottom: 400 }}
          animate={{ scale: zoomLevel }}
          transition={{ type: 'spring', damping: 20, stiffness: 200 }}
          className="w-[960px] h-[680px] relative origin-center cursor-grab active:cursor-grabbing"
        >
          {/* SVG Connection Lines */}
          <svg className="absolute inset-0 w-full h-full pointer-events-none z-0">
            <defs>
              <linearGradient id="edgeGradMastered" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stopColor="#10b981" stopOpacity="0.8" />
                <stop offset="100%" stopColor="#38bdf8" stopOpacity="0.8" />
              </linearGradient>
            </defs>

            {edges.map((edge, i) => {
              const src = nodeMap.get(edge.source);
              const tgt = nodeMap.get(edge.target);
              if (!src || !tgt) return null;

              const isDemonstrated =
                src.state === 'DEMONSTRATED_COMPETENCE' && tgt.state === 'DEMONSTRATED_COMPETENCE';
              const isHovered =
                hoveredNodeId === edge.source || hoveredNodeId === edge.target;

              return (
                <g key={i}>
                  <line
                    x1={src.x + 90}
                    y1={src.y + 40}
                    x2={tgt.x + 90}
                    y2={tgt.y + 40}
                    stroke={
                      isHovered
                        ? '#38bdf8'
                        : isDemonstrated
                        ? 'url(#edgeGradMastered)'
                        : 'var(--border-color)'
                    }
                    strokeWidth={isHovered ? 3 : isDemonstrated ? 2 : 1.5}
                    strokeDasharray={isDemonstrated ? undefined : '4 4'}
                    strokeOpacity={isHovered ? 1 : isDemonstrated ? 0.8 : 0.4}
                  />
                  {/* Signal Pulse Particle on Demonstrated Edge */}
                  {isDemonstrated && (
                    <motion.circle
                      r={3}
                      fill="#10b981"
                      animate={{
                        cx: [src.x + 90, tgt.x + 90],
                        cy: [src.y + 40, tgt.y + 40],
                        opacity: [0, 1, 0],
                      }}
                      transition={{
                        duration: 2.2 + (i % 3) * 0.4,
                        repeat: Infinity,
                        ease: 'easeInOut',
                      }}
                    />
                  )}
                </g>
              );
            })}
          </svg>

          {/* Node Cards on Canvas */}
          {filteredNodes.map((node) => {
            const catStyle = CATEGORY_COLORS[node.category] || CATEGORY_COLORS.Foundations;
            const isHovered = hoveredNodeId === node.id;

            return (
              <motion.div
                key={node.id}
                style={{
                  position: 'absolute',
                  left: `${node.x}px`,
                  top: `${node.y}px`,
                }}
                whileHover={{ scale: 1.05, zIndex: 30 }}
                whileTap={{ scale: 0.98 }}
                onMouseEnter={() => setHoveredNodeId(node.id)}
                onMouseLeave={() => setHoveredNodeId(null)}
                onClick={() => setActiveNode(node)}
                className={`w-48 p-3 rounded-2xl cursor-pointer border transition-all shadow-subtle ${
                  catStyle.bg
                } ${catStyle.border} ${
                  isHovered
                    ? 'ring-2 ring-accent shadow-glow'
                    : 'hover:border-accent/60'
                } bg-card/95 backdrop-blur-sm z-10`}
              >
                {/* Node Status Badge */}
                <div className="flex items-center justify-between mb-1.5">
                  <span
                    className="w-2 h-2 rounded-full"
                    style={{ backgroundColor: catStyle.dot }}
                  />
                  <span className="text-[10px] font-mono font-medium text-foreground-muted">
                    L{node.bloom_level}
                  </span>
                </div>

                {/* Node Title */}
                <div className="font-semibold text-xs text-foreground line-clamp-2 leading-snug">
                  {node.title}
                </div>

                {/* Score & Vector Bar */}
                <div className="mt-2 pt-2 border-t border-border/50 flex items-center justify-between text-[11px]">
                  <span className="text-foreground-secondary font-mono">
                    pyKT: {(node.pykt_probability * 100).toFixed(0)}%
                  </span>
                  {node.state === 'DEMONSTRATED_COMPETENCE' && (
                    <span className="flex items-center gap-1 text-[10px] font-bold text-success">
                      <Award className="w-3 h-3" /> DC
                    </span>
                  )}
                  {node.state === 'DECAY_WARNING' && (
                    <span className="flex items-center gap-1 text-[10px] font-bold text-warning animate-pulse">
                      <Clock className="w-3 h-3" /> Recall
                    </span>
                  )}
                </div>
              </motion.div>
            );
          })}
        </motion.div>
      </div>

      {/* Node Detail Deep-Dive Modal */}
      <NodeDetailModal
        node={activeNode}
        isOpen={Boolean(activeNode)}
        onClose={() => setActiveNode(null)}
        onLaunchFeynman={onLaunchFeynman}
        onTriggerDecayQuiz={onTriggerDecayQuiz}
      />
    </div>
  );
};
