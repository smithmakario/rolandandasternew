# Design System Master File

> **LOGIC:** When building a specific page, first check `design-system/pages/[page-name].md`.
> If that file exists, its rules **override** this Master file.
> If not, strictly follow the rules below.

---

**Project:** Roland & Aster
**Category:** Real Estate / Property Development (Lagos, Nigeria)

---

## Brand Overrides (Brochure Source of Truth)

The generated palette was overridden to match the company profile brochure and logo exports.

### Color Palette

| Role | Hex | CSS Variable | Usage |
|------|-----|--------------|-------|
| Black | `#000000` | `--color-black` | Footer, hero base |
| Champagne Gold | `#E6D19B` | `--color-champagne` | Logo, accents, CTAs on dark |
| Charcoal | `#231F20` | `--color-charcoal` | Content blocks, nav, cards |
| Off-white | `#F2F2F2` | `--color-offwhite` | Page backgrounds |
| White | `#FFFFFF` | `--color-white` | Text on dark panels |

### Typography

- **Font:** Montserrat (geometric sans-serif — matches brochure)
- **Logo treatment:** All caps, wide letter-spacing, stacked wordmark
- **Google Fonts:** `Montserrat:wght@300;400;500;600;700`

### Layout Language

- Split-column sections (image + content)
- Dark charcoal content blocks with white type
- Thin vertical rules as dividers
- Line-art SVG icons (Heroicons style)
- Architectural photography placeholders

---

## Page Pattern

**Pattern:** Portfolio Grid + Enterprise Gateway hybrid

**Section Order:**
1. Hero (vision statement + locations)
2. About (split layout, charcoal text block)
3. Services (split layout, icon list)
4. Portfolio (filterable grid — Completed / Ongoing)
5. CTA band ("Let's Create Your Vision")
6. Contact (form + details)
7. Footer (dark, gold logo)

---

## Component Specs

### Primary Button (on dark)
- Background: `#E6D19B`
- Text: `#231F20`
- Hover: `#FFFFFF`
- Shape: `rounded-full`, uppercase, `tracking-widest`

### Navigation
- Floating nav: `top-4 left-4 right-4`, `z-50`
- Background: `charcoal/95` with backdrop blur
- Active link: champagne underline

### Placeholder Images
- CSS gradient grid pattern on charcoal
- Label overlay: "Replace: [description]"
- Swap by replacing files in `assets/images/` without code changes

---

## Anti-Patterns (Do NOT Use)

- ❌ Generic teal/blue palette (not on-brand)
- ❌ Emojis as icons
- ❌ Poor or stock "happy family" photos
- ❌ Layout-shifting hover scale transforms
- ❌ Missing `cursor-pointer` on interactive elements
- ❌ Animations longer than 500ms

---

## Pre-Delivery Checklist

- [x] Brochure brand colors applied
- [x] Montserrat typography
- [x] SVG icons only (Heroicons)
- [x] Placeholder images with replace labels
- [x] Portfolio filter (All / Completed / Ongoing)
- [x] `prefers-reduced-motion` respected
- [x] Responsive: mobile nav, tap-to-call phones
- [x] Floating navbar with proper z-index
