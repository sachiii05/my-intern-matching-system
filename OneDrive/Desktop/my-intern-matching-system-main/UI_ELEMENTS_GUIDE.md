# UI Elements Guide - Modern Theme

## Complete Visual Reference

### Window Structure

```
┌─────────────────────────────────────────────────────────────────┐
│  Internship Recommendation System                              │
│  AI-Powered Career Matching (purple text)                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌─── Your Skills ────────────────────────────────────────┐   │
│  │                                                          │   │
│  │  Enter comma-separated skills:                          │   │
│  │  ┌────────────────────────────────────────────────────┐ │   │
│  │  │ e.g., Python, JavaScript, React, SQL, Flask        │ │   │
│  │  └────────────────────────────────────────────────────┘ │   │
│  │                                                          │   │
│  │  [Train Models] [🚀 Find Internships] [Clear]          │   │
│  │   (blue)         (purple)             (gray)            │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                 │
│  ┌─── Top Matches ───────────┐  ┌─ Recommendation Details ─┐ │
│  │ Title │ Company │ Scores  │  │                           │ │
│  ├───────┼─────────┼─────────┤  │  [Details appear here]    │ │
│  │       │         │         │  │                           │ │
│  │       │         │         │  │                           │ │
│  │  [Results table here]     │  └───────────────────────────┘ │
│  │                           │                                │
│  │                           │  ┌─ Skill Match Overview ────┐ │
│  │                           │  │                           │ │
│  └───────────────────────────┘  │    [Donut Chart]          │ │
│                                  │                           │ │
│                                  └───────────────────────────┘ │
│                                                                 │
│  Status: Ready                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## Component Details

### 1. Header Section
```
Position: Top of window
Height: ~100px
Background: #0a0a0f (deep dark)

Components:
├── Title
│   ├── Text: "Internship Recommendation System"
│   ├── Font: Segoe UI, 28pt, Bold
│   └── Color: #FFFFFF (white)
└── Subtitle
    ├── Text: "AI-Powered Career Matching"
    ├── Font: Segoe UI, 14pt, Regular
    └── Color: #8A65FF (purple) ← ACCENT COLOR
```

### 2. Input Card - "Your Skills"
```
Background: #14141f (dark card)
Border: 2px #3C3C50 (subtle gray)
Padding: 20px
Border Radius: Flat (Tkinter limitation)

Components:
├── Label
│   ├── Text: "Enter comma-separated skills:"
│   ├── Font: Segoe UI, 10pt
│   └── Color: #FFFFFF
│
├── Input Field
│   ├── Background: #232337 (dark input)
│   ├── Text Color: #FFFFFF
│   ├── Border: 2px #505064
│   ├── Focus Border: 2px #8A65FF (purple) ← HIGHLIGHTS ON FOCUS
│   ├── Height: ~40px (with padding)
│   └── Placeholder: "e.g., Python, JavaScript, React, SQL, Flask"
│
└── Button Row
    ├── [Train Models] - Secondary Button
    │   ├── Background: #232337
    │   ├── Text: #3B82F6 (blue)
    │   ├── Border: #3B82F6
    │   └── Hover: #2d2d4a
    │
    ├── [🚀 Find Internships] - Primary Button
    │   ├── Background: #8A65FF (purple) ← MAIN ACTION
    │   ├── Text: #FFFFFF
    │   ├── Border: #8A65FF
    │   ├── Hover: #9D7AFF (lighter purple)
    │   └── Font: Bold
    │
    └── [Clear] - Clear Button
        ├── Background: #2d2d4a
        ├── Text: #9CA3AF (gray)
        ├── Border: #3C3C50
        └── Hover: #3a3a5a
```

### 3. Results Table - "Top Matches"
```
Background: #14141f
Border: 2px #3C3C50
Padding: 8px

Structure:
┌──────────────┬─────────┬──────────┬───────────────┬──────────┬──────────┐
│ Internship   │ Company │ CF Score │ Confidence    │ Matched  │ Missing  │
│ Title        │         │          │ Score         │ Skills   │ Skills   │
├──────────────┼─────────┼──────────┼───────────────┼──────────┼──────────┤
│              │         │          │               │          │          │
│ [Row 1 - Background: #14141f, Text: #FFFFFF]                           │
│              │         │          │               │          │          │
├──────────────┼─────────┼──────────┼───────────────┼──────────┼──────────┤
│              │         │          │               │          │          │
│ [Row 2 - When selected: Background: #2d2d4a (purple tint)]            │
│              │         │          │               │          │          │
└──────────────┴─────────┴──────────┴───────────────┴──────────┴──────────┘

Styling:
├── Headers
│   ├── Background: #1a1a2e
│   ├── Text: #9CA3AF (gray)
│   └── Font: Segoe UI, 10pt, Bold
│
├── Rows
│   ├── Height: 30px (increased for readability)
│   ├── Text: #FFFFFF
│   └── Font: Segoe UI, 10pt
│
├── Selection
│   ├── Background: #2d2d4a (purple tint)
│   └── Text: #FFFFFF (stays white)
│
└── Scrollbar
    ├── Background: #232337
    └── Thumb: #505064
```

### 4. Detail Panel - "Recommendation Details"
```
Background: #14141f
Border: 2px #3C3C50
Padding: 8px

Components:
└── ScrolledText Widget
    ├── Background: #14141f
    ├── Text: #FFFFFF
    ├── Font: Segoe UI, 10pt
    ├── Scrollbar: #505064
    └── Content Format:
        │
        ├─ Internship: [Title] ([Company])
        ├─ Location: [Location] | Experience: [Years]
        ├─ Final Score: [Score] | Match: [Percentage]%
        ├─
        ├─ Required Skills:
        ├─ [Comma-separated list]
        ├─
        ├─ Matched Skills: (Green concept)
        ├─ [Comma-separated list]
        ├─
        └─ Missing Skills: (Red concept)
           [Comma-separated list]
```

### 5. Chart Panel - "Skill Match Overview"
```
Background: #14141f
Border: 2px #3C3C50
Padding: 8px

Components:
└── Matplotlib Donut Chart
    ├── Figure Background: #14141f
    ├── Axis Background: #1a1a2e
    │
    ├── Matched Segment
    │   ├── Color: #22C55E (green) ← SUCCESS COLOR
    │   ├── Label: "Matched"
    │   └── Font: Segoe UI, 9pt, Bold, White
    │
    ├── Missing Segment
    │   ├── Color: #EF4444 (red) ← ERROR COLOR
    │   ├── Label: "Missing"
    │   └── Font: Segoe UI, 9pt, Bold, White
    │
    ├── Edge Color: #14141f (blends with background)
    ├── Edge Width: 2px
    │
    └── Legend
        ├── Position: Bottom center
        ├── Font: Segoe UI, 9pt
        ├── Color: #FFFFFF
        └── No frame (frameon=False)
```

### 6. Status Bar
```
Position: Bottom of window
Height: ~30px
Background: #14141f
Border: 1px #3C3C50
Padding: 10px (horizontal), 5px (vertical)

Components:
└── Status Label
    ├── Text: "Ready" (or current status)
    ├── Font: Segoe UI, 9pt
    ├── Color: #9CA3AF (gray)
    └── Alignment: Left

Status Messages:
├── "Ready" - Initial state
├── "Training models..." - During training
├── "Generating recommendations..." - During search
├── "Showing X recommendation(s)." - Results shown
├── "No matching internships found." - No results
└── "Cleared." - After clearing
```

---

## Color Usage Map

### When Each Color Appears

#### Purple (#8A65FF) - PRIMARY ACCENT
- ✅ Subtitle text
- ✅ Primary button background
- ✅ Input field focus border
- ✅ LabelFrame titles (card headers)
- ✅ Interactive highlights

#### Blue (#3B82F6) - SECONDARY ACCENT
- ✅ Secondary button text
- ✅ Secondary button border
- ✅ Informational elements

#### Green (#22C55E) - SUCCESS
- ✅ Chart: Matched skills segment
- ✅ Conceptual: Success indicators

#### Red (#EF4444) - ERROR/MISSING
- ✅ Chart: Missing skills segment
- ✅ Conceptual: Items requiring attention

#### White (#FFFFFF) - PRIMARY TEXT
- ✅ Main title
- ✅ All body text
- ✅ Table content
- ✅ Detail panel text
- ✅ Chart labels

#### Gray (#9CA3AF) - SECONDARY TEXT
- ✅ Labels and descriptions
- ✅ Table headers
- ✅ Status bar
- ✅ Secondary information
- ✅ Clear button text

#### Dark Backgrounds
- ✅ #0a0a0f - Main window background
- ✅ #14141f - Card backgrounds
- ✅ #232337 - Input fields
- ✅ #1a1a2e - Chart axis, table headers
- ✅ #2d2d4a - Hover states, selections

---

## Interactive States

### Input Field
```
State: Normal
├── Border: #505064 (light gray)
└── Background: #232337

State: Focused (user clicks in)
├── Border: #8A65FF (purple) ← HIGHLIGHT!
└── Background: #232337 (same)

State: Has Text
└── Text Color: #FFFFFF
```

### Primary Button (🚀 Find Internships)
```
State: Normal
├── Background: #8A65FF (purple)
├── Text: #FFFFFF (white)
└── Border: #8A65FF

State: Hover
├── Background: #9D7AFF (lighter purple)
├── Text: #FFFFFF
└── Cursor: Hand/Pointer

State: Pressed
├── Background: #643CC8 (darker purple)
└── Text: #FFFFFF

State: Disabled (during processing)
└── Grayed out appearance
```

### Table Row
```
State: Normal
├── Background: #14141f
└── Text: #FFFFFF

State: Selected
├── Background: #2d2d4a (purple tint) ← HIGHLIGHT!
├── Text: #FFFFFF
└── Detail panel updates

State: Hover (if supported)
└── Slight brightness increase
```

---

## Typography Hierarchy

```
Level 1 - Main Title
├── Size: 28pt
├── Weight: Bold
├── Font: Segoe UI
├── Color: #FFFFFF
└── Usage: Window title

Level 2 - Subtitle
├── Size: 14pt
├── Weight: Regular
├── Font: Segoe UI
├── Color: #8A65FF (purple accent)
└── Usage: Tagline

Level 3 - Section Headers (Card Titles)
├── Size: 14pt
├── Weight: Bold
├── Font: Segoe UI
├── Color: #8A65FF (purple accent)
└── Usage: "Your Skills", "Top Matches", etc.

Level 4 - Body Text
├── Size: 10pt
├── Weight: Normal
├── Font: Segoe UI
├── Color: #FFFFFF
└── Usage: Labels, table content

Level 5 - Small Text
├── Size: 9pt
├── Weight: Normal
├── Font: Segoe UI
├── Color: #9CA3AF
└── Usage: Status bar, chart labels
```

---

## Spacing & Layout

### Padding Standards
```
Cards (LabelFrames):
├── Outer padding: 20px
└── Inner spacing: 8-12px between elements

Buttons:
├── Padding: 10px
└── Spacing between: 8px

Input Fields:
├── Inner padding (ipady): 8px
└── Outer margins: 8px

Sections:
├── Between major sections: 20px
└── Between cards: 8px
```

### Window Layout
```
Total Size: 1400px × 850px
Minimum: 1200px × 700px

Margins:
├── Main frame padding: 20px
├── Card spacing: 8px
└── Status bar margin: 8px top

Column Layout:
├── Results table: ~70% width
└── Detail panel: ~30% width
```

---

## Design Patterns Used

### Glassmorphism (Adapted)
- Semi-transparent appearance simulated with dark backgrounds
- Subtle borders (#3C3C50)
- Flat relief for modern look
- No actual blur (Tkinter limitation)

### Flat Design
- No gradients (solid colors)
- Minimal shadows
- Clean, simple shapes
- Focus on content

### Dark Mode Optimization
- High contrast text (#FFFFFF on dark)
- Colored accents for hierarchy
- Reduced brightness for comfort
- Strategic use of grays

### Modern UI Patterns
- Card-based layout
- Purple as primary brand color
- Consistent spacing
- Clear visual hierarchy

---

## Quick Reference Card

```
┌─────────────────────────────────────────────┐
│         MODERN THEME QUICK REFERENCE        │
├─────────────────────────────────────────────┤
│                                             │
│  PRIMARY COLORS:                            │
│  ● Purple #8A65FF - Main accent             │
│  ● Blue   #3B82F6 - Secondary accent        │
│  ● Green  #22C55E - Success                 │
│  ● Red    #EF4444 - Error                   │
│                                             │
│  BACKGROUNDS:                               │
│  ■ #0a0a0f - Main window                    │
│  ■ #14141f - Cards                          │
│  ■ #232337 - Inputs                         │
│                                             │
│  TEXT:                                      │
│  ▪ #FFFFFF - Primary text                   │
│  ▪ #9CA3AF - Secondary text                 │
│                                             │
│  FONTS:                                     │
│  ▸ Segoe UI                                 │
│  ▸ 9pt - 28pt range                         │
│                                             │
│  KEY INTERACTIONS:                          │
│  → Input focus: Purple border               │
│  → Button hover: Lighter shade              │
│  → Table select: Purple background          │
│  → Primary action: Purple button            │
│                                             │
└─────────────────────────────────────────────┘
```

---

**Use this guide** to understand exactly how each UI element looks and behaves in the modern theme!
