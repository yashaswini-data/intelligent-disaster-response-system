# 🎨 UI Color Palette & Styling Guide

## Color Scheme Reference

### Primary Colors
```css
/* Background Gradient */
.stApp {
    background: linear-gradient(135deg, #0a0e27 0%, #1a1f3a 100%);
}

/* Card Background with Glassmorphism */
.card {
    background: rgba(30, 41, 59, 0.5);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(148, 163, 184, 0.1);
    border-radius: 14px;
}
```

### Text Colors
```
Primary Text:     #f1f5f9  (Light white - headlines)
Secondary Text:   #cbd5e1  (Light gray - body text)
Tertiary Text:    #94a3b8  (Muted gray - labels)
Disabled Text:    #64748b  (Dark gray - footer)
```

### Accent Colors

#### 🔵 Blue (Primary/Information)
```css
.blue-gradient {
    background: linear-gradient(135deg, rgba(59, 130, 246, 0.15), rgba(37, 99, 235, 0.15));
    border-color: rgba(59, 130, 246, 0.3);
    color: #93c5fd;
}
```

#### 🔴 Red (High Risk/Alert)
```css
.red-gradient {
    background: linear-gradient(135deg, rgba(239, 68, 68, 0.15), rgba(220, 38, 38, 0.15));
    border-color: rgba(239, 68, 68, 0.4);
    color: #fca5a5;
}
```

#### 🟠 Orange (Medium Risk/Warning)
```css
.orange-gradient {
    background: linear-gradient(135deg, rgba(251, 146, 60, 0.15), rgba(249, 115, 22, 0.15));
    border-color: rgba(251, 146, 60, 0.4);
    color: #fed7aa;
}
```

#### 🟢 Green (Low Risk/Success)
```css
.green-gradient {
    background: linear-gradient(135deg, rgba(34, 197, 94, 0.15), rgba(22, 163, 74, 0.15));
    border-color: rgba(34, 197, 94, 0.4);
    color: #86efac;
}
```

#### 🟣 Purple (Information/Secondary)
```css
.purple-gradient {
    background: linear-gradient(135deg, rgba(168, 85, 247, 0.15), rgba(147, 51, 234, 0.15));
    border-color: rgba(168, 85, 247, 0.3);
    color: #d8b4fe;
}
```

#### 🩷 Pink (Action/Priority)
```css
.pink-gradient {
    background: linear-gradient(135deg, rgba(236, 72, 153, 0.15), rgba(219, 39, 119, 0.15));
    border-color: rgba(236, 72, 153, 0.3);
    color: #f472b6;
}
```

---

## Component Styling Reference

### Cards
```css
.modern-card {
    background: rgba(30, 41, 59, 0.5);
    border: 1px solid rgba(148, 163, 184, 0.1);
    border-radius: 14px;
    padding: 18px;
    backdrop-filter: blur(10px);
    transition: all 0.3s ease;
}

.modern-card:hover {
    border-color: rgba(148, 163, 184, 0.3);
    background: rgba(30, 41, 59, 0.7);
}
```

### Buttons
```css
.modern-button {
    background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
    color: white;
    border: 1px solid rgba(37, 99, 235, 0.3);
    border-radius: 12px;
    padding: 12px 20px;
    font-weight: 600;
    font-size: 14px;
    box-shadow: 0 4px 15px rgba(37, 99, 235, 0.2);
    transition: all 0.3s ease;
}

.modern-button:hover {
    background: linear-gradient(135deg, #1d4ed8 0%, #1e40af 100%);
    box-shadow: 0 6px 25px rgba(37, 99, 235, 0.4);
    transform: translateY(-2px);
}
```

### Input Fields
```css
.modern-input {
    background-color: rgba(15, 23, 42, 0.6);
    color: #e2e8f0;
    border: 1.5px solid rgba(100, 116, 139, 0.3);
    border-radius: 10px;
    padding: 12px 14px;
    font-size: 14px;
    transition: all 0.3s ease;
}

.modern-input:focus {
    border-color: rgba(37, 99, 235, 0.6);
    background-color: rgba(30, 41, 59, 0.8);
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
}
```

### Badges/Pills
```css
.modern-badge {
    background: [ACCENT_COLOR_WITH_0.1_ALPHA];
    border: 1px solid [ACCENT_COLOR_WITH_0.3_ALPHA];
    padding: 12px 16px;
    border-radius: 8px;
    font-size: 13px;
    color: [ACCENT_COLOR_BRIGHT];
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}
```

### Severity Indicators

#### 🚨 High Severity
```css
.severity-high {
    background: rgba(239, 68, 68, 0.15);
    border-color: rgba(239, 68, 68, 0.4);
    color: #fca5a5;
    icon: "🚨";
}
```

#### ⚠️ Medium Severity
```css
.severity-medium {
    background: rgba(251, 146, 60, 0.15);
    border-color: rgba(251, 146, 60, 0.4);
    color: #fed7aa;
    icon: "⚠️";
}
```

#### ✅ Low Severity
```css
.severity-low {
    background: rgba(34, 197, 94, 0.15);
    border-color: rgba(34, 197, 94, 0.4);
    color: #86efac;
    icon: "✅";
}
```

---

## Typography

### Headings
```css
h1 {
    font-size: 48px;
    font-weight: 800;
    color: #f1f5f9;
    letter-spacing: -1px;
}

h2, h3 {
    font-size: 16px;
    font-weight: 700;
    color: #f1f5f9;
    letter-spacing: -0.5px;
}

.label {
    font-size: 12px;
    color: #94a3b8;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.subtitle {
    font-size: 18px;
    color: #cbd5e1;
    font-weight: 500;
    letter-spacing: 0.3px;
}
```

---

## Spacing & Layout

```css
/* Standard Margins */
.section-spacing {
    margin-bottom: 24px;
    margin-top: 24px;
}

.large-spacing {
    margin-bottom: 32px;
}

/* Standard Padding */
.card-padding {
    padding: 18px;
}

.container-padding {
    padding: 32px;
}

/* Column Layouts */
.two-column {
    display: grid;
    grid-template-columns: 2fr 4fr;
    gap: 24px;
}

.four-column {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 16px;
}
```

---

## Glassmorphism Effects

```css
.glassmorphic {
    background: rgba(30, 41, 59, 0.5);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(148, 163, 184, 0.1);
    border-radius: 14px;
}

/* Stronger blur */
.glassmorphic-strong {
    background: rgba(30, 41, 59, 0.7);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(148, 163, 184, 0.2);
}
```

---

## Responsive Design

```css
/* Mobile (< 640px) */
@media (max-width: 640px) {
    .two-column {
        grid-template-columns: 1fr;
    }
    
    .four-column {
        grid-template-columns: repeat(2, 1fr);
    }
    
    h1 {
        font-size: 32px;
    }
}

/* Tablet (640px - 1024px) */
@media (min-width: 640px) and (max-width: 1024px) {
    .four-column {
        grid-template-columns: repeat(2, 1fr);
    }
}
```

---

## Animation & Transitions

```css
/* Standard transition */
.smooth {
    transition: all 0.3s ease;
}

/* Faster transition */
.snappy {
    transition: all 0.15s ease;
}

/* Hover effect */
.hoverable:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 25px rgba(0, 0, 0, 0.2);
}

/* Button ripple effect */
@keyframes ripple {
    to {
        opacity: 0;
        transform: scale(4);
    }
}
```

---

## Accessibility

```css
/* Focus states */
button:focus, input:focus {
    outline: 2px solid rgba(37, 99, 235, 0.5);
    outline-offset: 2px;
}

/* High contrast text */
.high-contrast {
    color: #f1f5f9;
    background: rgba(10, 14, 39, 0.9);
}

/* Large touch targets */
button {
    min-height: 44px;
    min-width: 44px;
}
```

---

## Shadow System

```css
/* Subtle shadow */
.shadow-sm {
    box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
}

/* Medium shadow */
.shadow-md {
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

/* Large shadow */
.shadow-lg {
    box-shadow: 0 10px 15px rgba(0, 0, 0, 0.1);
}

/* Glow effect */
.glow {
    box-shadow: 0 0 20px rgba(37, 99, 235, 0.3);
}
```

---

## Usage Examples

### Creating a Custom Card
```python
st.markdown(
    f"""
    <div style='
        background: linear-gradient(135deg, rgba(59, 130, 246, 0.15), rgba(37, 99, 235, 0.15));
        border: 1px solid rgba(59, 130, 246, 0.3);
        border-radius: 14px;
        padding: 18px;
        backdrop-filter: blur(10px);
    '>
        <div style='font-size: 11px; color: #94a3b8; font-weight: 600; text-transform: uppercase; margin-bottom: 8px;'>
            Label
        </div>
        <div style='font-size: 20px; color: #93c5fd; font-weight: 700;'>
            Content
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
```

### Creating a Severity Badge
```python
severity_level = "High"
colors = {
    "High": ("rgba(239, 68, 68, 0.15)", "rgba(239, 68, 68, 0.4)", "#fca5a5"),
    "Medium": ("rgba(251, 146, 60, 0.15)", "rgba(251, 146, 60, 0.4)", "#fed7aa"),
    "Low": ("rgba(34, 197, 94, 0.15)", "rgba(34, 197, 94, 0.4)", "#86efac"),
}

bg, border, text = colors[severity_level]

st.markdown(
    f"""
    <div style='
        background: {bg};
        border: 1px solid {border};
        border-radius: 10px;
        padding: 12px 16px;
        text-align: center;
        color: {text};
        font-weight: 600;
    '>
        {severity_level} Severity
    </div>
    """,
    unsafe_allow_html=True,
)
```

---

## Integration Tips

1. **Consistency**: Always use the same colors for similar elements
2. **Hierarchy**: Use larger fonts and brighter colors for important content
3. **Spacing**: Maintain 24px minimum spacing between major sections
4. **Icons**: Use emojis consistently for visual recognition
5. **Feedback**: Show hover states and transitions for interactive elements
6. **Accessibility**: Ensure sufficient contrast and focus states

---

*Color Palette & Styling Guide - Updated June 13, 2026*
