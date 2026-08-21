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
