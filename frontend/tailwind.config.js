/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        primary: {
          DEFAULT: 'var(--color-primary-main)',
          hover: 'var(--color-primary-hover)',
          active: 'var(--color-primary-active)',
          light: 'var(--color-primary-light)',
        },
        secondary: {
          DEFAULT: 'var(--color-secondary-main)',
          hover: 'var(--color-secondary-hover)',
          active: 'var(--color-secondary-active)',
          light: 'var(--color-secondary-light)',
        },
        tertiary: {
          DEFAULT: 'var(--color-tertiary-main)',
          hover: 'var(--color-tertiary-hover)',
        },
        accent: 'var(--color-tertiary-main)',
        
        // Status
        success: 'var(--color-success)',
        warning: 'var(--color-warning)',
        error: 'var(--color-error)',
        info: 'var(--color-info)',
        purple: 'var(--color-purple)',

        // Surface Colors (Backgrounds for badges, alerts)
        surface: {
          DEFAULT: 'var(--color-bg-surface)',
          success: 'var(--color-surface-success)',
          warning: 'var(--color-surface-warning)',
          error: 'var(--color-surface-error)',
          info: 'var(--color-surface-info)',
          purple: 'var(--color-surface-purple)',
        },

        // Text Highlight Colors (On Surface)
        highlight: {
          success: 'var(--color-text-success-highlight)',
          warning: 'var(--color-text-warning-highlight)',
          error: 'var(--color-text-error-highlight)',
          info: 'var(--color-text-info-highlight)',
          purple: 'var(--color-text-purple-highlight)',
        },

        // Text (Aliased for convenience)
        title: 'var(--color-text-title)',
        content: 'var(--color-text-content)',
        muted: 'var(--color-text-muted)',
        placeholder: 'var(--color-text-placeholder)',
        inverse: 'var(--color-text-inverse)',

        // Backgrounds (Aliased)
        body: 'var(--color-bg-body)',
        container: 'var(--color-bg-container)',
        overlay: 'var(--color-bg-overlay)',
        'secondary-bg': 'var(--color-bg-secondary)',
        'input-bg': 'var(--color-bg-input)',
        
        // Borders (Aliased)
        'border-light': 'var(--color-border-light)',
        'border-medium': 'var(--color-border-medium)',
        'border-divider': 'var(--color-border-divider)',
        'border-focus': 'var(--color-border-focus)',
      },
      fontFamily: {
        sans: ['Inter', 'sans-serif'],
      },
      backgroundColor: theme => ({
        ...theme('colors'),
        'body': 'var(--color-bg-body)',
        'container': 'var(--color-bg-container)',
        'surface': 'var(--color-bg-surface)',
        'table-header': 'var(--color-bg-table-header)',
      }),
      textColor: theme => ({
        ...theme('colors'),
        'title': 'var(--color-text-title)',
        'content': 'var(--color-text-content)',
        'muted': 'var(--color-text-muted)',
        'placeholder': 'var(--color-text-placeholder)',
      }),
      borderColor: theme => ({
        ...theme('colors'),
        'light': 'var(--color-border-light)',
        'medium': 'var(--color-border-medium)',
        'divider': 'var(--color-border-divider)',
        'focus': 'var(--color-border-focus)',
      })
    },
  },
  plugins: [],
}
