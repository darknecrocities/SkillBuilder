# web-ui — Extended Reference Guide

## 4. Fluid Typography & Spatial Layout with `clamp()`

Prohibit step-ladder media queries that abruptly jump text sizes across viewport breakpoints. Use smooth mathematical scaling curves:

```css
:root {
  /* Fluid Typography: clamp(MIN, PREFERRED, MAX) */
  --font-fluid-sm: clamp(0.8125rem, 0.78rem + 0.16vw, 0.875rem);
  --font-fluid-base: clamp(0.9375rem, 0.88rem + 0.28vw, 1.0625rem);
  --font-fluid-lg: clamp(1.125rem, 1.02rem + 0.52vw, 1.375rem);
  --font-fluid-xl: clamp(1.5rem, 1.25rem + 1.25vw, 2.25rem);
  --font-fluid-hero: clamp(2.25rem, 1.6rem + 3.25vw, 4.5rem);

  /* Fluid Spacing */
  --space-gutter: clamp(1rem, 0.8rem + 1vw, 2.5rem);
}
```

---

## 5. Single-Zenith Sub-Pixel Lighting & Depth

Render UI cards with physical depth and optical grounding:
- **Top Specular Hairline**: A subtle top inset border representing natural overhead directional light.
- **Dual-Layer Shadows**: Separate ambient atmospheric occlusion from directional key light.

```css
.elevated-card {
  background: var(--color-surface-elevated);
  border: 1px solid var(--color-border-subtle);
  border-radius: 16px;
  box-shadow:
    inset 0 1px 0 0 rgba(255, 255, 255, 0.08), /* Single-zenith top specular hairline */
    0 1px 2px 0 rgba(0, 0, 0, 0.24),           /* Ambient contact shadow */
    0 8px 24px -4px rgba(0, 0, 0, 0.42);        /* Key directional shadow */
}
```

---

## 6. Accessible Focus States & Tap Target Budget

- **Accessible Focus Rings**: Never suppress outline without an explicit replacement:
  ```css
  :focus-visible {
    outline: 2px solid var(--color-accent);
    outline-offset: 2px;
  }
  ```
- **Minimum Interactive Bounds**: Minimum `44x44px` clickable bounding box on all touch and pointer controls.
