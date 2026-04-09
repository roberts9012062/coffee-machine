# UI Color Scheme Documentation

This document defines the semantic color system used in the application. The system is designed to support both Light and Dark modes with high contrast and visual consistency.

## 1. Color Palette Overview

The color scheme is built using CSS Custom Properties (Variables) and is integrated with Tailwind CSS.

### 1.1 Light Theme
Designed for clarity, using cool grays for structure and bright blues for actions.

| Category | Variable | Value (Tailwind Reference) | Usage |
|----------|----------|----------------------------|-------|
| **Primary** | `--color-primary-main` | `#2563eb` (Blue 600) | Primary buttons, links, active states |
| | `--color-primary-hover` | `#1d4ed8` (Blue 700) | Hover states for primary actions |
| | `--color-primary-light` | `#eff6ff` (Blue 50) | Background tints, active navigation items |
| **Secondary** | `--color-secondary-main` | `#64748b` (Slate 500) | Secondary icons, muted borders |
| **Text** | `--color-text-title` | `#111827` (Gray 900) | Headings, strong emphasis |
| | `--color-text-content` | `#374151` (Gray 700) | Body text, form inputs |
| | `--color-text-muted` | `#6b7280` (Gray 500) | Meta data, hints, disabled text |
| **Background** | `--color-bg-body` | `#f3f4f6` (Gray 100) | Main page background |
| | `--color-bg-container` | `#ffffff` (White) | Cards, Modals, Dropdowns |
| | `--color-bg-secondary` | `#f9fafb` (Gray 50) | Sidebar, Table Headers, Section backgrounds |
| **Border** | `--color-border-light` | `#e5e7eb` (Gray 200) | Dividers, Table borders |
| | `--color-border-medium` | `#d1d5db` (Gray 300) | Input borders, Card borders |

### 1.2 Dark Theme
Designed for eye comfort in low light, using deep slate grays and desaturated blues.

| Category | Variable | Value (Tailwind Reference) | Usage |
|----------|----------|----------------------------|-------|
| **Primary** | `--color-primary-main` | `#3b82f6` (Blue 500) | Primary buttons, links (Lighter for contrast) |
| | `--color-primary-hover` | `#60a5fa` (Blue 400) | Hover states (Even lighter) |
| | `--color-primary-light` | `rgba(59, 130, 246, 0.15)` | Background tints (Transparent) |
| **Secondary** | `--color-secondary-main` | `#94a3b8` (Slate 400) | Secondary icons, muted borders |
| **Text** | `--color-text-title` | `#f9fafb` (Gray 50) | Headings, strong emphasis |
| | `--color-text-content` | `#d1d5db` (Gray 300) | Body text, form inputs |
| | `--color-text-muted` | `#9ca3af` (Gray 400) | Meta data, hints |
| **Background** | `--color-bg-body` | `#111827` (Gray 900) | Main page background |
| | `--color-bg-container` | `#1f2937` (Gray 800) | Cards, Modals, Dropdowns |
| | `--color-bg-secondary` | `#111827` (Gray 900) | Sidebar, Table Headers (blends with body or slightly distinct) |
| **Border** | `--color-border-light` | `#374151` (Gray 700) | Dividers, Table borders |
| | `--color-border-medium` | `#4b5563` (Gray 600) | Input borders |

## 2. Status Colors

Status colors follow a standard semantic pattern.

| Status | Variable | Light Mode | Dark Mode |
|--------|----------|------------|-----------|
| **Success** | `--color-success` | `#059669` (Emerald 600) | `#34d399` (Emerald 400) |
| **Warning** | `--color-warning` | `#d97706` (Amber 600) | `#fbbf24` (Amber 400) |
| **Error** | `--color-error` | `#dc2626` (Red 600) | `#f87171` (Red 400) |
| **Info** | `--color-info` | `#2563eb` (Blue 600) | `#60a5fa` (Blue 400) |

## 3. Implementation Details

### CSS Variables
All colors are defined in `src/assets/css/color-variables.css`. The `.dark` class on the root element triggers the dark mode overrides.

### Semantic Naming
We use semantic naming (e.g., `bg-container`, `text-title`) rather than descriptive naming (e.g., `bg-white`, `text-black`) to ensure themes work automatically.

### Usage in Vue Components
Use Tailwind utility classes that reference these variables:
- `bg-container`: For cards
- `text-title`: For headings
- `border-light`: For dividers

Example:
```html
<div class="bg-container border border-light rounded-lg shadow-sm">
  <h2 class="text-title font-bold">Settings</h2>
  <p class="text-content">Manage your account preferences.</p>
</div>
```
