---
name: Job Command Centre
colors:
  surface: '#f7f9fb'
  surface-dim: '#d8dadc'
  surface-bright: '#f7f9fb'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f2f4f6'
  surface-container: '#eceef0'
  surface-container-high: '#e6e8ea'
  surface-container-highest: '#e0e3e5'
  on-surface: '#191c1e'
  on-surface-variant: '#464555'
  inverse-surface: '#2d3133'
  inverse-on-surface: '#eff1f3'
  outline: '#777587'
  outline-variant: '#c7c4d8'
  surface-tint: '#4d44e3'
  primary: '#3525cd'
  on-primary: '#ffffff'
  primary-container: '#4f46e5'
  on-primary-container: '#dad7ff'
  inverse-primary: '#c3c0ff'
  secondary: '#565e74'
  on-secondary: '#ffffff'
  secondary-container: '#dae2fd'
  on-secondary-container: '#5c647a'
  tertiary: '#7e3000'
  on-tertiary: '#ffffff'
  tertiary-container: '#a44100'
  on-tertiary-container: '#ffd2be'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#e2dfff'
  primary-fixed-dim: '#c3c0ff'
  on-primary-fixed: '#0f0069'
  on-primary-fixed-variant: '#3323cc'
  secondary-fixed: '#dae2fd'
  secondary-fixed-dim: '#bec6e0'
  on-secondary-fixed: '#131b2e'
  on-secondary-fixed-variant: '#3f465c'
  tertiary-fixed: '#ffdbcc'
  tertiary-fixed-dim: '#ffb695'
  on-tertiary-fixed: '#351000'
  on-tertiary-fixed-variant: '#7b2f00'
  background: '#f7f9fb'
  on-background: '#191c1e'
  surface-variant: '#e0e3e5'
typography:
  display:
    fontFamily: Hanken Grotesk
    fontSize: 36px
    fontWeight: '700'
    lineHeight: 44px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Hanken Grotesk
    fontSize: 28px
    fontWeight: '600'
    lineHeight: 36px
    letterSpacing: -0.01em
  headline-md:
    fontFamily: Hanken Grotesk
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
  body-lg:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  label-md:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.02em
  label-sm:
    fontFamily: Inter
    fontSize: 11px
    fontWeight: '500'
    lineHeight: 14px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 4px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 40px
  container-max: 1200px
  gutter: 20px
---

## Brand & Style
The design system for this product is built on the principles of **focused productivity and professional calm**. Targeted at students and recent graduates, the UI avoids overwhelming users during the high-stress period of job hunting. 

The aesthetic is **Modern Minimalist**, drawing inspiration from toolsets like Linear and Notion. It prioritizes information density through clear hierarchy and intentional whitespace rather than decorative elements. The emotional goal is to provide a sense of "command"—a structured, dependable environment where the user feels in control of their career trajectory.

## Colors
The palette is rooted in a neutral foundation to ensure the interface recedes, allowing user data to take center stage. 

- **Primary Canvas**: A soft off-white (`#F8FAFC`) is used for the background to reduce eye strain compared to pure white.
- **Accent**: A confident Indigo (`#4F46E5`) is used strictly for primary call-to-actions and active navigation states.
- **Semantic Feedback**: The status and priority colors are calibrated to meet WCAG AA contrast standards against the light background. These colors should be applied using a "soft badge" technique: a low-opacity background tint with high-contrast text for maximum readability and a clean look.

## Typography
The system utilizes **Hanken Grotesk** for headlines to provide a sharp, contemporary edge that feels professional yet modern. **Inter** is used for all body copy and UI labels due to its exceptional legibility at small sizes and its neutral, systematic character.

- Use **display** and **headline-lg** sparingly for page titles.
- **body-md** is the workhorse for table data and descriptions.
- **label-md** should be used for all-caps section headers or badge text to create clear visual separation.

## Layout & Spacing
The layout follows a **fluid grid** model with a maximum container width of 1200px for dashboard views to maintain scannability. 

- **Sidebar**: A fixed 240px left-hand sidebar for primary navigation.
- **Padding**: Generous `lg` (24px) padding is applied to main content containers to maintain the "Notion-like" airy feel.
- **Rhythm**: All spacing is derived from a 4px base unit. Vertical rhythm between card elements should consistently use `md` (16px) or `lg` (24px) spacing to avoid visual clutter.

## Elevation & Depth
This design system uses **Tonal Layers** combined with **Ambient Shadows** to create a subtle sense of hierarchy without heavy borders.

- **Level 0 (Background)**: `#F8FAFC` - The base canvas.
- **Level 1 (Cards/Sidebar)**: Pure white `#FFFFFF`. Surfaces that sit on the background.
- **Level 2 (Active/Hover States)**: Use a very soft, diffused shadow: `0px 4px 12px rgba(0, 0, 0, 0.05)`.
- **Outlines**: A thin 1px border (`#E2E8F0`) is used on cards and inputs to provide definition, ensuring the UI remains crisp on all display types.

## Shapes
A **Rounded** (`0.5rem`) language is applied to all primary UI elements including cards, buttons, and input fields. 

- **Standard Elements**: 8px (0.5rem) radius.
- **Large Containers**: 16px (1rem) radius for major modal or card sections.
- **Badges**: Use a fully rounded pill shape (999px) for status and priority indicators to distinguish them from interactive buttons.

## Components
- **Buttons**: Primary buttons use the Indigo accent with white text. Secondary buttons use a white background with a 1px `#E2E8F0` border.
- **Status Badges**: Use a 12% opacity background of the semantic color with the 100% opacity color for the text (e.g., Applied: 12% Blue bg / 100% Blue text).
- **Input Fields**: Default state uses a white background with a subtle border. Focus state moves to a 1px Indigo border with a soft Indigo outer glow (2px).
- **Lists/Tables**: Rows should have a subtle hover state (`#F1F5F9`) and maintain clear alignment with `body-md` typography.
- **Kanban Cards**: Utilize the Level 1 elevation (White surface + 1px border). Vertical priority markers should be a 4px thick strip on the left edge of the card using the priority color tokens.
- **Empty States**: Use monochromatic illustrations and `body-lg` text to guide the user when no jobs are yet "commanded."