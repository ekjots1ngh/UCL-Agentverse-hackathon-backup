# Visual/UX Checklist ✨

This document ensures consistent, polished UI across the entire dashboard.

## ✅ Implemented Features

### 1. Light/Dark Mode Toggle
- [x] Dark class on `<html>` element via `document.documentElement.classList.toggle('dark')`
- [x] Tailwind `dark:` variants on all components
- [x] Toggle button in header (Sun/Moon icons)
- [x] Persisted in localStorage
- [x] Auto-applies on page load

**Implementation:**
```javascript
// App.jsx
const [darkMode, setDarkMode] = useState(() => {
  const saved = localStorage.getItem('darkMode');
  return saved ? JSON.parse(saved) : false;
});

useEffect(() => {
  document.documentElement.classList.toggle('dark', darkMode);
  localStorage.setItem('darkMode', JSON.stringify(darkMode));
}, [darkMode]);
```

---

### 2. Rounded-2xl Cards
- [x] All cards use `rounded-2xl` (18px border radius)
- [x] Input panels: `rounded-2xl`
- [x] KPI cards: `rounded-2xl`
- [x] Chart containers: `rounded-2xl`
- [x] Insights panel: `rounded-2xl`
- [x] Kanban board: `rounded-2xl`
- [x] Task cards: `rounded-2xl`
- [x] Buttons: `rounded-lg` (12px for smaller elements)

**Why rounded-2xl?**
More modern, softer, and friendly compared to standard `rounded-lg`. Creates a premium feel.

---

### 3. Soft Borders
- [x] Light mode: `border-gray-200`
- [x] Dark mode: `border-gray-700`
- [x] Consistent across all cards
- [x] Subtle, not harsh

**Color Values:**
- `border-gray-200` → `#E5E7EB` (light mode)
- `border-gray-700` → `#374151` (dark mode)

---

### 4. Subtle Shadows
- [x] All cards have `shadow-sm` (small shadow)
- [x] Hover states use `hover:shadow-md`
- [x] No harsh drop shadows

**Shadow Definitions:**
- `shadow-sm` → `0 1px 2px 0 rgb(0 0 0 / 0.05)` - Very subtle
- `shadow-md` → `0 4px 6px -1px rgb(0 0 0 / 0.1)` - On hover

---

### 5. Consistent Spacing
- [x] Card padding: `p-4` (16px)
- [x] Grid gaps: `gap-4` (16px)
- [x] Section spacing: `space-y-4` or `space-y-6`
- [x] Button padding: `px-4 py-2` or `px-3 py-1.5` (small)
- [x] Icon gaps: `gap-2` (8px)

**Spacing Scale:**
- `gap-2` = 8px (tight)
- `gap-4` = 16px (standard)
- `gap-6` = 24px (loose)

---

### 6. Muted Grays for Secondary Text
- [x] Light mode: `text-gray-500` (#6B7280)
- [x] Dark mode: `text-gray-400` (#9CA3AF)
- [x] Applied to: labels, hints, metadata, timestamps
- [x] Primary text: `text-gray-900 dark:text-white`

**Text Hierarchy:**
```css
/* Primary (headings, titles) */
text-gray-900 dark:text-white

/* Secondary (labels, metadata) */
text-gray-500 dark:text-gray-400

/* Tertiary (disabled, placeholder) */
text-gray-400 dark:text-gray-500
```

---

### 7. Icons from lucide-react
- [x] Priority: `<Flame />` (red/yellow/green based on level)
- [x] Assignee: `<User />` (neutral gray)
- [x] Status: `<CircleDot />` (neutral gray)
- [x] Other icons: GitBranch, TrendingUp, Users, Target, CheckCircle, AlertCircle

**Icon Colors:**
```jsx
// Priority
<Flame className="w-3 h-3 text-red-600 dark:text-red-400" /> // High
<Flame className="w-3 h-3 text-yellow-600 dark:text-yellow-400" /> // Medium
<Flame className="w-3 h-3 text-green-600 dark:text-green-400" /> // Low

// Assignee (neutral)
<User className="w-3 h-3 text-gray-500 dark:text-gray-400" />

// Status (neutral)
<CircleDot className="w-3 h-3 text-gray-500 dark:text-gray-400" />
```

---

### 8. Empty States
- [x] Kanban columns: "No items"
- [x] Centered text
- [x] Muted color: `text-gray-400 dark:text-gray-500`
- [x] Adequate padding: `py-8`

**Implementation:**
```jsx
{groupedTasks[status].length === 0 ? (
  <div className="text-center py-8 text-sm text-gray-400 dark:text-gray-500">
    No items
  </div>
) : (
  // Render items
)}
```

---

## 🎨 Color Palette

### Primary Colors
| Element | Light Mode | Dark Mode |
|---------|-----------|-----------|
| Background | `bg-gray-50` (#F9FAFB) | `bg-gray-900` (#111827) |
| Card | `bg-white` (#FFFFFF) | `bg-gray-800` (#1F2937) |
| Border | `border-gray-200` (#E5E7EB) | `border-gray-700` (#374151) |
| Text (primary) | `text-gray-900` (#111827) | `text-white` (#FFFFFF) |
| Text (secondary) | `text-gray-500` (#6B7280) | `text-gray-400` (#9CA3AF) |

### Accent Colors
| Element | Color |
|---------|-------|
| Blue (primary) | `bg-blue-600` (#2563EB) |
| Green (success) | `bg-green-600` (#16A34A) |
| Purple (JIRA) | `bg-purple-600` (#9333EA) |
| Emerald (agent) | `bg-emerald-600` (#059669) |
| Orange (velocity) | `text-orange-600` (#EA580C) |

---

## 🧩 Component Patterns

### Card Structure
```jsx
<div className="bg-white dark:bg-gray-800 rounded-2xl border border-gray-200 dark:border-gray-700 p-4 shadow-sm">
  <h3 className="text-sm font-semibold mb-3 text-gray-900 dark:text-white">
    Title
  </h3>
  <div className="space-y-3">
    {/* Content */}
  </div>
</div>
```

### Button Variants
```jsx
// Primary
<button className="px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-lg font-medium text-sm">

// Secondary
<button className="px-3 py-1.5 bg-gray-200 dark:bg-gray-600 hover:bg-gray-300 dark:hover:bg-gray-500 text-gray-900 dark:text-white rounded-lg">

// Success
<button className="px-3 py-1.5 bg-green-600 hover:bg-green-700 text-white rounded-lg">
```

### Input Fields
```jsx
<input
  className="w-full px-3 py-2 rounded-lg border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-700 text-sm focus:ring-2 focus:ring-blue-500 focus:border-transparent"
/>
```

### Metadata Row (Icon + Text)
```jsx
<div className="flex items-center gap-2 text-xs text-gray-500 dark:text-gray-400">
  <User className="w-3 h-3" />
  <span>John Doe</span>
</div>
```

---

## 📱 Responsive Design

### Grid Breakpoints
```css
/* Mobile (default) */
grid-cols-1

/* Tablet (768px+) */
md:grid-cols-2

/* Desktop (1024px+) */
lg:grid-cols-4
```

### Example Usage
```jsx
// KPI strip: 2 cols on mobile, 4 on desktop
<div className="grid grid-cols-2 lg:grid-cols-4 gap-4">

// Charts: 1 col on mobile, 2 on desktop
<div className="grid grid-cols-1 lg:grid-cols-2 gap-4">

// Kanban: 1 col on mobile, 2 on tablet, 4 on desktop
<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
```

---

## ⚡ Transitions & Animations

### Hover Effects
```css
transition-colors /* Color changes */
transition-shadow /* Shadow changes */
transition-all    /* Multiple properties */
```

### Loading States
```css
disabled:opacity-50 /* Disabled buttons */
```

### Example
```jsx
<button className="... hover:bg-blue-700 transition-colors disabled:opacity-50">
```

---

## ✨ Polish Details

### Progress Bars
- Rounded-full background and fill
- Smooth transitions: `transition-all`
- Height: `h-2` (8px)

```jsx
<div className="w-full bg-gray-200 dark:bg-gray-600 rounded-full h-2">
  <div
    className="bg-blue-600 h-2 rounded-full transition-all"
    style={{ width: `${percent}%` }}
  />
</div>
```

### Badges (Status, Count)
- Rounded-full for pills
- Small padding: `px-2 py-1`
- Muted backgrounds: `bg-gray-200 dark:bg-gray-700`

```jsx
<span className="text-xs bg-gray-200 dark:bg-gray-700 text-gray-700 dark:text-gray-300 px-2 py-1 rounded-full">
  3
</span>
```

### Focus States
- Ring on focus: `focus:ring-2 focus:ring-blue-500`
- Remove default border: `focus:border-transparent`

---

## 🚀 Performance Tips

1. **Minimize re-renders**: Use `React.memo()` for static components
2. **Lazy load charts**: Use `React.lazy()` for Recharts components
3. **Debounce inputs**: Use debounce on search/filter inputs
4. **Optimize images**: Use WebP format, lazy loading
5. **CSS-in-JS**: Tailwind purges unused styles in production

---

## 🎯 Accessibility (A11y)

- [ ] Add `aria-label` to icon-only buttons
- [ ] Use semantic HTML (`<header>`, `<main>`, `<section>`)
- [ ] Ensure color contrast ratios meet WCAG AA standards
- [ ] Add keyboard navigation support
- [ ] Use `alt` text for images
- [ ] Add loading states with `aria-busy`

**Example:**
```jsx
<button
  aria-label="Toggle theme"
  className="..."
>
  {darkMode ? <Sun /> : <Moon />}
</button>
```

---

## ✅ Final Checklist

Before shipping, verify:

- [ ] All cards are `rounded-2xl`
- [ ] All cards have `shadow-sm`
- [ ] Borders use `border-gray-200 dark:border-gray-700`
- [ ] Spacing is consistent (`p-4`, `gap-4`)
- [ ] Secondary text uses `text-gray-500 dark:text-gray-400`
- [ ] Icons are 3x3 (`w-3 h-3`) or 4x4 (`w-4 h-4`)
- [ ] Empty states show "No items"
- [ ] Dark mode works on all components
- [ ] Hover effects are smooth (`transition-colors`)
- [ ] Loading states show on async actions
- [ ] Responsive on mobile/tablet/desktop
- [ ] No console errors or warnings
- [ ] No layout shift on load

---

## 🎨 Design System Summary

**Typography:**
- Headings: `font-bold` or `font-semibold`
- Body: `font-medium` or regular
- Labels: `text-xs` or `text-sm`
- Monospace: `font-mono` (for JIRA keys, code)

**Sizing:**
- Icons (small): `w-3 h-3` (12px)
- Icons (medium): `w-4 h-4` (16px)
- Icons (large): `w-8 h-8` (32px)
- Buttons (small): `px-3 py-1.5 text-xs`
- Buttons (default): `px-4 py-2 text-sm`

**Spacing:**
- Tight: `gap-2` (8px)
- Standard: `gap-4` (16px)
- Loose: `gap-6` (24px)

**Borders:**
- Standard: `border` (1px)
- Radius (small): `rounded-lg` (12px)
- Radius (default): `rounded-2xl` (18px)
- Radius (pill): `rounded-full`

---

**Status:** ✅ All UX requirements implemented!
