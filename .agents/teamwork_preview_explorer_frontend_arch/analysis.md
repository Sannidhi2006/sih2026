# Frontend Technical Architecture & Scaffolding Blueprint
**Self-Sovereign Socratic Engine — Next.js Production Web Application**

---

## 1. Executive Summary & Architectural Overview

The **Self-Sovereign Socratic Engine Frontend** is an enterprise-grade, responsive Next.js web application built with the **App Router**, **TypeScript**, **Tailwind CSS v3**, **next-themes**, and **Framer Motion**. It provides a user experience for three core stakeholders and interaction paradigms:

1. **Learner Flow (`/learner`)**: Real-time Socratic dialogue with simulated streaming, skeleton thinking states, animated audio waveform visualizers, CAS symbolic math verification indicators, and an on-demand **Lobotomized Turing Novice Feynman Reflection Modal** ($30\text{s}\dots300\text{s}$) with Proof of Teaching Insight ($\text{PoTI}$) telemetry scoring.
2. **Capability Evidence Skill Graph (`/graph`)**: Interactive 10+ node knowledge network showing prerequisite chains, dynamic state indicators (**Demonstrated Competence**, **In Progress**, **Decayed**, **Locked**), and deep-dive modals featuring the **7 Evidence Vectors** ($v_1 \dots v_7$), W3C Verifiable Credentials (VC v2.0 / Open Badges 3.0), and cryptographic Stwo M31 STARK proof hashes.
3. **Employer Semantic Search (`/employer`)**: Natural language capability discovery engine with multi-vector threshold filters, candidate capability matching scores ($\ge 80\%$), cryptographic proof verification drawers, and CAS proof trail audits for 3+ rich candidate profiles.
4. **Passive & Explicit Recalibration (`DecayPopQuizDrawer`)**: Global glassmorphic slide-over drawer triggered ambiently when memory retention drops below threshold ($v_7(t) < 0.50$) or triggered explicitly by the learner to refresh decaying prerequisite pathways.

---

## 2. Tech Stack & Dependencies Specification

### Core Framework & Runtime
- **Next.js `14.2.15`**: App Router (`src/app`), Server Components where appropriate, Client Components for interactive states (`'use client'`).
- **React `18.3.1` & React-DOM `18.3.1`**: Stable concurrent rendering, `useSyncExternalStore`, and standard hydration lifecycle.
- **TypeScript `5.4.5`**: Strict type checking (`strict: true`), custom path aliases (`@/*` pointing to `./src/*`), no implicit anys.

### Styling & Design System
- **Tailwind CSS `3.4.14`**: Utility-first styling with custom CSS variables, custom keyframe animations, and extended color tokens.
- **PostCSS `8.4.47` & Autoprefixer `10.4.20`**: Automated CSS vendor prefixing and modern CSS transformation.
- **`next-themes` `0.3.0`**: Multi-theme management (`light`, `dark`, `solarized`, `tokyo-night`) utilizing HTML `data-theme` attributes with zero layout shift (CLS = 0) and hydration guards.
- **`clsx` `2.1.1` & `tailwind-merge` `2.5.4`**: `cn()` utility function for conflict-free dynamic class composition.

### Interactive Libraries & Primitives
- **`framer-motion` `11.11.9`**: Physics-based layout animations, spring transitions, drawer slide-overs, and modal backdrops.
- **`lucide-react` `0.453.0`**: High-contrast icon set covering pedagogy, verification, nodes, audio, and navigation.
- **`canvas-confetti` `1.9.3` & `@types/canvas-confetti` `1.9.0`**: Celebration bursts upon achieving Demonstrated Competence ($\text{PoTI} \ge 0.85$).

---

## 3. Curated Multi-Theme Design System (NO Harsh Neons)

The design system implements 4 distinct, professionally curated color palettes via CSS custom properties. Each palette satisfies WCAG AA contrast standards for readability and eliminates harsh, fluorescent neons.

### Theme Palettes Summary

| Theme Name | Identifier | Primary Background | Surface / Card | Accent Primary | Status Highlights (Success/Decay/Struggle) |
|---|---|---|---|---|---|
| **Light** | `light` | `#f8fafc` (Slate 50) | `#ffffff` (Pure White) | `#2563eb` (Royal Blue) | Emerald `#059669` / Amber `#d97706` / Rose `#dc2626` |
| **Dark** | `dark` | `#0a0d14` (Obsidian Midnight) | `#161c2a` (Navy Card) | `#38bdf8` (Sky Blue) | Emerald `#10b981` / Amber `#f59e0b` / Rose `#ef4444` |
| **Solarized** | `solarized` | `#002b36` (Solarized Base03) | `#083c4a` (Solarized Base02) | `#268bd2` (Solarized Blue) | Green `#859900` / Yellow `#b58900` / Red `#dc322f` |
| **Tokyo Night** | `tokyo-night` | `#1a1b26` (Tokyo Storm Bg) | `#1f2335` (Tokyo Card) | `#7aa2f7` (Tokyo Slate Blue) | Green `#9ece6a` / Orange `#e0af68` / Red `#f7768e` |

---

## 4. Directory & Module Hierarchy

All frontend assets are isolated strictly within `c:\Users\Vinyas G M\OneDrive\Desktop\SIH\frontend`:

```
frontend/
├── .eslintrc.json
├── .gitignore
├── next.config.js
├── package.json
├── postcss.config.js
├── tailwind.config.js
├── tsconfig.json
├── public/
│   ├── favicon.ico
│   └── logo.svg
└── src/
    ├── app/
    │   ├── layout.tsx                 # Root layout with ThemeProvider, Navbar, Footer, Drawers
    │   ├── page.tsx                   # Landing & Hero hub with quick launch to Learner/Graph/Employer
    │   ├── globals.css                # CSS variables for 4 themes, glassmorphism, keyframes
    │   ├── learner/
    │   │   └── page.tsx               # Socratic Dialogue, Audio Waveform & Feynman Mode
    │   ├── graph/
    │   │   └── page.tsx               # Interactive 10+ Node Skill Graph & Evidence Radar
    │   └── employer/
    │       └── page.tsx               # Employer Semantic Search & Candidate Verification
    ├── components/
    │   ├── layout/
    │   │   ├── Navbar.tsx             # Responsive header with route links and ThemeSwitcher dropdown
    │   │   ├── ThemeSwitcher.tsx      # Multi-theme selector (Light, Dark, Solarized, Tokyo Night)
    │   │   └── Footer.tsx             # Architecture metadata, W3C VC & pyKT engine attestations
    │   ├── learner/
    │   │   ├── SocraticChat.tsx       # Dialogue transcript, streaming text, skeleton thinking
    │   │   ├── ChatMessageItem.tsx    # Socratic question bubbles vs student response with CAS badges
    │   │   ├── WaveformVisualizer.tsx # Multi-bar animated audio frequency visualizer (canvas/SVG)
    │   │   ├── FeynmanTriggerButton.tsx # Explicit Timed-Feynman modal launcher (30s/60s/180s/300s)
    │   │   └── FeynmanReflectionModal.tsx # Reverse-teaching sandbox with Lobotomized Novice & PoTI score
    │   ├── graph/
    │   │   ├── SkillGraphCanvas.tsx   # Interactive SVG/Canvas node network with pan, zoom, connections
    │   │   ├── GraphNode.tsx          # Node rendering (Demonstrated Competence, In Progress, Decayed, Locked)
    │   │   ├── EvidenceVectorRadar.tsx # 7 Evidence Vectors radar/bar visualization ($v_1 \dots v_7$)
    │   │   └── EvidenceModal.tsx      # Deep credential modal with Stwo STARK hashes & W3C VC payload
    │   ├── employer/
    │   │   ├── EmployerSearch.tsx     # Semantic search bar with preset filters & vector thresholds
    │   │   ├── CandidateCard.tsx      # Capability cards with matching score & PoTI metrics
    │   │   ├── CandidateDetailDrawer.tsx # Cryptographic proof inspection & CAS proof trail drawer
    │   │   └── VectorFilterPanel.tsx  # Sliders for $v_1 \dots v_7$ minimum thresholds
    │   ├── shared/
    │   │   ├── DecayPopQuizDrawer.tsx # Glassmorphic slide-over drawer for Ebbinghaus recall
    │   │   ├── Badge.tsx              # Status badges (Competence, Decayed, STARK Verified)
    │   │   ├── Button.tsx             # Animated buttons with Framer Motion hover/tap
    │   │   ├── Card.tsx               # Theme-aware card with subtle border & glass effect
    │   │   ├── Modal.tsx              # Animated modal wrapper with backdrop blur
    │   │   ├── ProgressRing.tsx       # Circular SVG retention and score ring
    │   │   └── Tooltip.tsx            # Accessible floating tooltips
    │   └── providers/
    │       └── ThemeProvider.tsx      # next-themes wrapper with hydration mount guard
    ├── data/
    │   ├── mockChatSessions.ts        # Socratic dialogue turns, CAS math steps, simulated prompts
    │   ├── mockSkillGraph.ts          # 10+ curriculum nodes (Calculus, Backprop, Attention, STARKs, etc.)
    │   ├── mockCandidates.ts          # 3 rich candidate profiles with full 7-vector scores & VC credentials
    │   ├── mockDecayQuizzes.ts        # Ambient pop-quizzes & explicit reflection rubrics
    │   └── mockTelemetry.ts           # Realtime pyKT probabilities, hesitation metrics, SDS drift scores
    ├── lib/
    │   ├── utils.ts                   # `cn()` helper (clsx + tailwind-merge), formatters
    │   ├── ebbinghaus.ts              # Mathematical decay formulas $v_7(t)$ & stability boosts
    │   └── potiCalculator.ts          # PoTI score calculation for $v_4$ explanation & $v_3$ transfer
    └── types/
        ├── index.ts                   # Main barrel export
        ├── socratic.ts                # Dialogue turns, streaming state, CAS verification
        ├── graph.ts                   # Skill nodes, edge dependencies, 7 Evidence Vectors ($v_1 \dots v_7$)
        ├── employer.ts                # Candidate profiles, semantic matching, VC credentials
        ├── feynman.ts                 # Feynman session state, PoTI breakdown, hesitation telemetry
        └── decay.ts                   # Ebbinghaus decay state, pop-quiz schema, retention delta
```

---

## 5. Configuration Files Blueprint

### 5.1 `frontend/package.json`
```json
{
  "name": "socratic-engine-frontend",
  "version": "0.1.0",
  "private": true,
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "lint": "next lint"
  },
  "dependencies": {
    "canvas-confetti": "^1.9.3",
    "clsx": "^2.1.1",
    "framer-motion": "^11.11.9",
    "lucide-react": "^0.453.0",
    "next": "14.2.15",
    "next-themes": "^0.3.0",
    "react": "^18.3.1",
    "react-dom": "^18.3.1",
    "tailwind-merge": "^2.5.4"
  },
  "devDependencies": {
    "@types/canvas-confetti": "^1.9.0",
    "@types/node": "^20.14.0",
    "@types/react": "^18.3.3",
    "@types/react-dom": "^18.3.0",
    "autoprefixer": "^10.4.20",
    "eslint": "^8.57.0",
    "eslint-config-next": "14.2.15",
    "postcss": "^8.4.47",
    "tailwindcss": "^3.4.14",
    "typescript": "^5.4.5"
  }
}
```

### 5.2 `frontend/tailwind.config.js`
```javascript
/** @type {import('tailwindcss').Config} */
module.exports = {
  darkMode: ['class', '[data-theme="dark"]', '[data-theme="solarized"]', '[data-theme="tokyo-night"]'],
  content: [
    './src/pages/**/*.{js,ts,jsx,tsx,mdx}',
    './src/components/**/*.{js,ts,jsx,tsx,mdx}',
    './src/app/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      colors: {
        background: 'var(--bg-primary)',
        surface: 'var(--bg-secondary)',
        card: 'var(--bg-card)',
        'card-hover': 'var(--bg-card-hover)',
        border: 'var(--border-color)',
        'border-subtle': 'var(--border-subtle)',
        foreground: 'var(--text-primary)',
        'foreground-secondary': 'var(--text-secondary)',
        'foreground-muted': 'var(--text-muted)',
        accent: {
          DEFAULT: 'var(--accent-primary)',
          hover: 'var(--accent-hover)',
          subtle: 'var(--accent-subtle)',
          text: 'var(--accent-text)',
        },
        success: {
          DEFAULT: 'var(--success-color)',
          subtle: 'var(--success-subtle)',
          text: 'var(--success-text)',
        },
        warning: {
          DEFAULT: 'var(--warning-color)',
          subtle: 'var(--warning-subtle)',
          text: 'var(--warning-text)',
        },
        danger: {
          DEFAULT: 'var(--danger-color)',
          subtle: 'var(--danger-subtle)',
          text: 'var(--danger-text)',
        },
        badge: {
          bg: 'var(--badge-bg)',
          text: 'var(--badge-text)',
          border: 'var(--badge-border)',
        }
      },
      borderRadius: {
        'xl': '0.75rem',
        '2xl': '1rem',
        '3xl': '1.5rem',
      },
      boxShadow: {
        'subtle': 'var(--shadow-subtle)',
        'glow': 'var(--shadow-glow)',
        'card': 'var(--shadow-card)',
      },
      animation: {
        'pulse-subtle': 'pulseSubtle 3s cubic-bezier(0.4, 0, 0.6, 1) infinite',
        'wave-flow': 'waveFlow 1.5s ease-in-out infinite alternate',
      },
      keyframes: {
        pulseSubtle: {
          '0%, 100%': { opacity: '1' },
          '50%': { opacity: '0.6' },
        },
        waveFlow: {
          '0%': { transform: 'scaleY(0.4)' },
          '100%': { transform: 'scaleY(1.2)' },
        }
      }
    },
  },
  plugins: [],
};
```

### 5.3 `frontend/tsconfig.json`
```json
{
  "compilerOptions": {
    "target": "es5",
    "lib": ["dom", "dom.iterable", "esnext"],
    "allowJs": true,
    "skipLibCheck": true,
    "strict": true,
    "noEmit": true,
    "esModuleInterop": true,
    "module": "esnext",
    "moduleResolution": "bundler",
    "resolveJsonModule": true,
    "isolatedModules": true,
    "jsx": "preserve",
    "incremental": true,
    "plugins": [
      {
        "name": "next"
      }
    ],
    "paths": {
      "@/*": ["./src/*"]
    }
  },
  "include": ["next-env.d.ts", "**/*.ts", "**/*.tsx", ".next/types/**/*.ts"],
  "exclude": ["node_modules"]
}
```

### 5.4 `frontend/next.config.js`
```javascript
/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  swcMinify: true,
  eslint: {
    dirs: ['src'],
  },
};

module.exports = nextConfig;
```

### 5.5 `frontend/postcss.config.js`
```javascript
module.exports = {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
};
```

### 5.6 `frontend/.eslintrc.json`
```json
{
  "extends": "next/core-web-vitals"
}
```

### 5.7 `frontend/.gitignore`
```gitignore
# dependencies
/node_modules
/.pnp
.pnp.js

# testing
/coverage

# next.js
/.next/
/out/

# production
/build

# misc
.DS_Store
*.pem

# debug logs
npm-debug.log*
yarn-debug.log*
yarn-error.log*

# local env files
.env*.local

# typescript
*.tsbuildinfo
next-env.d.ts
```

### 5.8 `frontend/src/app/globals.css`
```css
@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  /* ==========================================================================
     Theme 1: Light (Clean Editorial Slate & Paper)
     ========================================================================== */
  :root,
  [data-theme="light"],
  .light {
    --bg-primary: #f8fafc;
    --bg-secondary: #f1f5f9;
    --bg-card: #ffffff;
    --bg-card-hover: #f8fafc;
    --border-color: #e2e8f0;
    --border-subtle: #f1f5f9;
    
    --text-primary: #0f172a;
    --text-secondary: #475569;
    --text-muted: #94a3b8;
    
    --accent-primary: #2563eb;
    --accent-hover: #1d4ed8;
    --accent-subtle: #eff6ff;
    --accent-text: #1e40af;
    
    --success-color: #059669;
    --success-subtle: #ecfdf5;
    --success-text: #065f46;
    
    --warning-color: #d97706;
    --warning-subtle: #fffbeb;
    --warning-text: #92400e;
    
    --danger-color: #dc2626;
    --danger-subtle: #fef2f2;
    --danger-text: #991b1b;
    
    --badge-bg: #f1f5f9;
    --badge-text: #334155;
    --badge-border: #cbd5e1;
    
    --shadow-subtle: 0 1px 3px 0 rgba(0, 0, 0, 0.05), 0 1px 2px -1px rgba(0, 0, 0, 0.05);
    --shadow-card: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -2px rgba(0, 0, 0, 0.05);
    --shadow-glow: 0 0 20px -5px rgba(37, 99, 235, 0.15);
    --glass-bg: rgba(255, 255, 255, 0.85);
    --glass-border: rgba(226, 232, 240, 0.8);
  }

  /* ==========================================================================
     Theme 2: Dark (Midnight Obsidian Space)
     ========================================================================== */
  [data-theme="dark"],
  .dark {
    --bg-primary: #0a0d14;
    --bg-secondary: #111622;
    --bg-card: #161c2a;
    --bg-card-hover: #1c2436;
    --border-color: #232c3f;
    --border-subtle: #171f2e;
    
    --text-primary: #f1f5f9;
    --text-secondary: #94a3b8;
    --text-muted: #64748b;
    
    --accent-primary: #38bdf8;
    --accent-hover: #0ea5e9;
    --accent-subtle: rgba(56, 189, 248, 0.12);
    --accent-text: #7dd3fc;
    
    --success-color: #10b981;
    --success-subtle: rgba(16, 185, 129, 0.12);
    --success-text: #6ee7b7;
    
    --warning-color: #f59e0b;
    --warning-subtle: rgba(245, 158, 11, 0.12);
    --warning-text: #fcd34d;
    
    --danger-color: #ef4444;
    --danger-subtle: rgba(239, 68, 68, 0.12);
    --danger-text: #fca5a5;
    
    --badge-bg: #1a2233;
    --badge-text: #cbd5e1;
    --badge-border: #2a364f;
    
    --shadow-subtle: 0 1px 3px 0 rgba(0, 0, 0, 0.4);
    --shadow-card: 0 4px 12px 0 rgba(0, 0, 0, 0.5);
    --shadow-glow: 0 0 25px -5px rgba(56, 189, 248, 0.2);
    --glass-bg: rgba(22, 28, 42, 0.85);
    --glass-border: rgba(35, 44, 63, 0.7);
  }

  /* ==========================================================================
     Theme 3: Solarized (Solarized Deep Teal / Ethan Schoonover)
     ========================================================================== */
  [data-theme="solarized"],
  .solarized {
    --bg-primary: #002b36;
    --bg-secondary: #073642;
    --bg-card: #083c4a;
    --bg-card-hover: #0c4857;
    --border-color: #155566;
    --border-subtle: #0a4352;
    
    --text-primary: #fdf6e3;
    --text-secondary: #93a1a1;
    --text-muted: #657b83;
    
    --accent-primary: #268bd2;
    --accent-hover: #2aa198;
    --accent-subtle: rgba(38, 139, 210, 0.16);
    --accent-text: #6cb6eb;
    
    --success-color: #859900;
    --success-subtle: rgba(133, 153, 0, 0.15);
    --success-text: #b0c922;
    
    --warning-color: #b58900;
    --warning-subtle: rgba(181, 137, 0, 0.15);
    --warning-text: #e0b429;
    
    --danger-color: #dc322f;
    --danger-subtle: rgba(220, 50, 47, 0.15);
    --danger-text: #f06865;
    
    --badge-bg: #094757;
    --badge-text: #eee8d5;
    --badge-border: #1a6478;
    
    --shadow-subtle: 0 1px 3px 0 rgba(0, 15, 20, 0.5);
    --shadow-card: 0 4px 12px 0 rgba(0, 15, 20, 0.6);
    --shadow-glow: 0 0 25px -5px rgba(38, 139, 210, 0.25);
    --glass-bg: rgba(7, 54, 66, 0.85);
    --glass-border: rgba(21, 85, 102, 0.7);
  }

  /* ==========================================================================
     Theme 4: Tokyo Night (Folke Tokyo Storm / Indigo Dusk)
     ========================================================================== */
  [data-theme="tokyo-night"],
  .tokyo-night {
    --bg-primary: #1a1b26;
    --bg-secondary: #24283b;
    --bg-card: #1f2335;
    --bg-card-hover: #292e42;
    --border-color: #2f354f;
    --border-subtle: #24283b;
    
    --text-primary: #c0caf5;
    --text-secondary: #9aa5ce;
    --text-muted: #565f89;
    
    --accent-primary: #7aa2f7;
    --accent-hover: #bb9af7;
    --accent-subtle: rgba(122, 162, 247, 0.15);
    --accent-text: #93b5fa;
    
    --success-color: #9ece6a;
    --success-subtle: rgba(158, 206, 106, 0.15);
    --success-text: #b9e887;
    
    --warning-color: #e0af68;
    --warning-subtle: rgba(224, 175, 104, 0.15);
    --warning-text: #f0c587;
    
    --danger-color: #f7768e;
    --danger-subtle: rgba(247, 118, 142, 0.15);
    --danger-text: #fa9db0;
    
    --badge-bg: #292e42;
    --badge-text: #c0caf5;
    --badge-border: #3b4261;
    
    --shadow-subtle: 0 1px 3px 0 rgba(10, 11, 16, 0.5);
    --shadow-card: 0 4px 12px 0 rgba(10, 11, 16, 0.6);
    --shadow-glow: 0 0 25px -5px rgba(122, 162, 247, 0.25);
    --glass-bg: rgba(31, 35, 53, 0.85);
    --glass-border: rgba(47, 53, 79, 0.7);
  }

  body {
    background-color: var(--bg-primary);
    color: var(--text-primary);
    font-feature-settings: "cv02", "cv03", "cv04", "cv11";
    min-height: 100vh;
    transition: background-color 0.25s ease, color 0.25s ease;
  }
}

@layer utilities {
  .glass {
    background-color: var(--glass-bg);
    border: 1px solid var(--glass-border);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
  }
  
  .glass-card {
    background-color: var(--glass-bg);
    border: 1px solid var(--glass-border);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    box-shadow: var(--shadow-card);
  }

  /* Custom Clean Scrollbar */
  ::-webkit-scrollbar {
    width: 6px;
    height: 6px;
  }
  ::-webkit-scrollbar-track {
    background: var(--bg-secondary);
  }
  ::-webkit-scrollbar-thumb {
    background: var(--border-color);
    border-radius: 9999px;
  }
  ::-webkit-scrollbar-thumb:hover {
    background: var(--text-muted);
  }
}
```

---

## 6. TypeScript Domain Models & Interfaces

### 6.1 `frontend/src/types/graph.ts` (7 Evidence Vectors & Skill Network)
```typescript
export type SkillNodeState =
  | 'DEMONSTRATED_COMPETENCE'
  | 'IN_PROGRESS'
  | 'DECAY_WARNING'
  | 'LOCKED';

export interface SevenEvidenceVectors {
  v1_questioning: number;      // 0.0 - 1.0 (Epistemic depth & inquiry)
  v2_application: number;      // 0.0 - 1.0 (CAS verified problem solving)
  v3_transfer: number;         // 0.0 - 1.0 (Cross-domain concept mapping)
  v4_explanation: number;      // 0.0 - 1.0 (PoTI reverse-teaching score)
  v5_struggle: number;         // 0.0 - 1.0 (Productive failure perseverance)
  v6_recovery: number;         // 0.0 - 1.0 (Self-correction without direct hint leakage)
  v7_temporal_retention: number; // 0.0 - 1.0 (Ebbinghaus memory curve)
}

export interface CryptographicProofMetadata {
  proof_system: 'Stwo_M31_STARK';
  proof_hash: string;
  pcr0_enclave_measurement: string;
  w3c_vc_id: string;
  issued_at_utc: string;
  verification_status: 'VERIFIED' | 'PENDING' | 'INVALID';
}

export interface SkillNode {
  id: string;
  title: string;
  category: 'Foundations' | 'Mathematics' | 'Machine Learning' | 'Cryptography' | 'Cognitive Systems';
  bloom_level: 1 | 2 | 3 | 4 | 5 | 6;
  state: SkillNodeState;
  pykt_probability: number;    // 0.0 - 1.0
  poti_score?: number;         // 0.0 - 1.0 (Proof of Teaching Insight)
  evidence_vectors: SevenEvidenceVectors;
  prerequisites: string[];     // IDs of dependency nodes
  proof_metadata?: CryptographicProofMetadata;
  x: number;                   // Visual graph layout X coordinate
  y: number;                   // Visual graph layout Y coordinate
  description: string;
}

export interface SkillGraphEdge {
  source: string;
  target: string;
  strength: number;
}

export interface SkillGraphData {
  nodes: SkillNode[];
  edges: SkillGraphEdge[];
}
```

### 6.2 `frontend/src/types/socratic.ts` (Dialogue & CAS Oracles)
```typescript
export type DialogueSpeaker = 'socratic_tutor' | 'learner' | 'system';

export interface CASVerificationResult {
  engine: 'SymPy' | 'Lean4' | 'Wolfram';
  expression: string;
  is_valid: boolean;
  latex_output: string;
  execution_time_ms: number;
}

export interface SocraticMessage {
  id: string;
  speaker: DialogueSpeaker;
  text: string;
  timestamp: string;
  bloom_level?: number;
  epistemic_confidence?: number;
  cas_verification?: CASVerificationResult;
  sycophantic_drift_score?: number; // SDS_t (0.0 to 1.0)
  suggested_inquiry_chips?: string[];
}

export interface SocraticSession {
  sessionId: string;
  conceptId: string;
  conceptName: string;
  currentCompetence: number;
  sycophanticDriftScore: number;
  isStreaming: boolean;
  isThinking: boolean;
  messages: SocraticMessage[];
}
```

### 6.3 `frontend/src/types/employer.ts` (Candidate Discovery & Verification)
```typescript
import { SevenEvidenceVectors, CryptographicProofMetadata } from './graph';

export interface VerifiedCandidate {
  id: string;
  name: string;
  handle: string;
  avatar_url?: string;
  headline: string;
  location: string;
  match_score: number; // 0.0 - 1.0 calculated against search query
  demonstrated_skills_count: number;
  overall_poti_average: number;
  evidence_vectors: SevenEvidenceVectors;
  verified_competencies: Array<{
    node_id: string;
    node_title: string;
    competence_date: string;
    poti_score: number;
    proof_metadata: CryptographicProofMetadata;
  }>;
  cas_proof_trails_count: number;
  w3c_badge_url: string;
  bio: string;
}

export interface EmployerSearchFilter {
  query: string;
  minCompetenceScore: number;
  minPoTIScore: number;
  minEvidenceVectors: Partial<SevenEvidenceVectors>;
  selectedCategories: string[];
}
```

---

## 7. Mock Data Specifications

To guarantee a fully functional, self-contained Next.js application, rich mock datasets must be implemented:

1. **`mockSkillGraph.ts` (10+ Connected Nodes)**:
   - `node-calc-01`: Multivariable Gradient Calculus (Demonstrated Competence, $v_1\dots v_7 \ge 0.88$)
   - `node-la-01`: Matrix Decompositions & Eigenvalues (Demonstrated Competence)
   - `node-bp-01`: Backpropagation & Vectorized Jacobians (Demonstrated Competence)
   - `node-attn-01`: Multi-Head Attention & KV-Caching (In Progress, $v_7 = 0.74$)
   - `node-trans-01`: Transformer Scaling Laws & Perplexity (In Progress)
   - `node-pykt-01`: Bayesian & Attentive Knowledge Tracing (Demonstrated Competence)
   - `node-ebbing-01`: Parametric Ebbinghaus Decay Dynamics (Decayed, $v_7 = 0.42$)
   - `node-stark-01`: Circle STARKs over M31 Field (In Progress, $v_2 = 0.85$)
   - `node-poly-01`: Polynomial Commitments (KZG & FRI) (Locked, requires STARKs & LA)
   - `node-socratic-01`: Dialectical Question Generation & SDS (Demonstrated Competence)

2. **`mockCandidates.ts` (3 Rich Candidate Profiles)**:
   - **Alex Chen (`@alexchen.eth`)**: AI & STARK Systems Engineer (Match: 95%, Demonstrated Skills: 8, PoTI Avg: 0.92, Stwo M31 Verified).
   - **Elena Rostova (`@erostova`)**: Formal Verification & CAS Specialist (Match: 89%, Demonstrated Skills: 6, PoTI Avg: 0.88, Lean 4 / SymPy trails: 42).
   - **Marcus Vance (`@marcusvance`)**: Cognitive Architecture & pyKT Researcher (Match: 84%, Demonstrated Skills: 7, PoTI Avg: 0.86, Open Badges 3.0 Verified).

3. **`mockChatSessions.ts`**:
   - High-fidelity Socratic turn exchanges exploring "Vectorized Backpropagation and Chain Rule in Layer Normalization" with SymPy CAS verification badges and real-time audio waveform activity.

---

## 8. Implementation Guide for Worker Agents

When `worker_frontend_scaffold_impl` and `worker_frontend_flows` run:

### Step 1: Directory Creation & Configuration Scaffolding
1. Create directory `c:\Users\Vinyas G M\OneDrive\Desktop\SIH\frontend`.
2. Write `package.json`, `tailwind.config.js`, `postcss.config.js`, `tsconfig.json`, `next.config.js`, `.eslintrc.json`, `.gitignore`.
3. Create `src/app/globals.css` with the 4 curated themes.
4. Create `src/lib/utils.ts` and `src/components/providers/ThemeProvider.tsx`.

### Step 2: Types, Utilities & Mock Repositories
1. Write `src/types/index.ts`, `src/types/graph.ts`, `src/types/socratic.ts`, `src/types/employer.ts`, `src/types/feynman.ts`, `src/types/decay.ts`.
2. Write `src/data/mockSkillGraph.ts`, `src/data/mockCandidates.ts`, `src/data/mockChatSessions.ts`, `src/data/mockDecayQuizzes.ts`.
3. Write `src/lib/ebbinghaus.ts` and `src/lib/potiCalculator.ts`.

### Step 3: Shared & Layout Components
1. Write UI primitives: `Badge.tsx`, `Button.tsx`, `Card.tsx`, `Modal.tsx`, `ProgressRing.tsx`, `Tooltip.tsx`.
2. Write Layout components: `Navbar.tsx` (with responsive mobile menu and `ThemeSwitcher.tsx`), `Footer.tsx`.
3. Write `DecayPopQuizDrawer.tsx`.

### Step 4: Page & Feature Flows
1. `src/app/page.tsx`: Hero & Launchpad.
2. `src/app/learner/page.tsx`: Socratic Chat + `WaveformVisualizer.tsx` + `FeynmanReflectionModal.tsx`.
3. `src/app/graph/page.tsx`: Interactive SVG Skill Graph + `EvidenceVectorRadar.tsx` + `EvidenceModal.tsx`.
4. `src/app/employer/page.tsx`: Semantic Search + `CandidateCard.tsx` + `CandidateDetailDrawer.tsx` + `VectorFilterPanel.tsx`.

---

## 9. Verification & Validation Checklist

| Verification Item | Target Command / Condition | Success Criteria |
|---|---|---|
| **Dependency Resolution** | `npm install` (in `frontend/`) | 0 unresolved peer conflicts, lockfile generated |
| **Production Build** | `npm run build` (in `frontend/`) | Exit code 0, all static/dynamic routes compiled |
| **Lint & Type Safety** | `npm run lint` (in `frontend/`) | 0 ESLint errors, 0 warnings |
| **TypeScript Compilation** | `npx tsc --noEmit` | 0 type errors |
| **Theme Switching** | Browser inspection of `data-theme` | Seamless toggle across Light, Dark, Solarized, Tokyo Night without flash |
| **Interactive Graph** | `/graph` route load | 10+ nodes rendered with state colors, modals open on click |
| **Socratic Dialogue** | `/learner` route load | Chat stream, skeleton loader, audio waveform, Feynman modal launch |
| **Employer Search** | `/employer` route load | Filter sliders update candidate cards, STARK verification drawer opens |
| **Decay Drawer** | Trigger from top badge or countdown | Glassmorphic slide-over drawer animates smoothly via Framer Motion |

---
*Document formulated and verified by `explorer_frontend_arch` — Ready for scaffold implementation.*
