### Create an Animated Product Roadmap with Morph Transitions

> **Persona:** Product Launch Coordinator | **Difficulty:** Intermediate | **Tags:** `ppt` `create` `morph` `animation` `tech`

Build a premium 6-slide product roadmap deck with morph transitions between timeline and feature spotlights — from a single chat message.

**Download:** [nexus2-roadmap.pptx](use-cases/ppt/files/nexus2-roadmap.pptx) · [nexus2-roadmap.py](use-cases/ppt/files/nexus2-roadmap.py)

![Create an Animated Product Roadmap with Morph Transitions](use-cases/ppt/files/nexus2-roadmap-screenshot.png)

**See also:** [Add Shapes](ppt-shape-add) · [Set Shape Properties](ppt-shape-set) · [Slide Transitions](ppt-slide-set) · [Add Slides](ppt-slide-add) · [Batch Commands](command-batch) · [Morph Check](ppt-morph-check)

---

**User:**
> Hey, I need a PowerPoint for our Q3 product roadmap — something that actually looks good, not the usual boring slides. Here's what I need:
> 
> - Title slide with our product name "Nexus 2.0" and tagline "Built for What's Next"
> - A timeline slide showing 4 quarters (Q1–Q4) with milestones — use shapes or icons, not just a boring table
> - A "Feature Spotlight" slide for each of these 3 features: Smart Sync, AutoDraft, LiveBoard
> - A closing slide that says "Shipping Soon. Stay Tuned."
> 
> Big thing: I want morph transitions between the timeline slide and the feature spotlights so it feels like we're zooming into each milestone. The color palette should be dark navy + electric blue + white. Can you make it feel premium?

**Agent** creates all 6 slides with branded styling, morph transitions, and feature spotlights:

<details>
<summary>Show commands (90 commands)</summary>

```bash
officecli create nexus2-roadmap.pptx
```

**01-slides-add.json:**
```json
[
  {
    "op": "add",
    "parent": "/",
    "type": "slide",
    "props": {
      "layout": "blank",
      "background": "0A0F2E",
      "transition": "fade"
    }
  },
  {
    "op": "add",
    "parent": "/",
    "type": "slide",
    "props": {
      "layout": "blank",
      "background": "0A0F2E",
      "transition": "fade"
    }
  },
  {
    "op": "add",
    "parent": "/",
    "type": "slide",
    "props": {
      "layout": "blank",
      "background": "0A0F2E",
      "transition": "morph"
    }
  },
  {
    "op": "add",
    "parent": "/",
    "type": "slide",
    "props": {
      "layout": "blank",
      "background": "0A0F2E",
      "transition": "morph"
    }
  },
  {
    "op": "add",
    "parent": "/",
    "type": "slide",
    "props": {
      "layout": "blank",
      "background": "0A0F2E",
      "transition": "morph"
    }
  },
  {
    "op": "add",
    "parent": "/",
    "type": "slide",
    "props": {
      "layout": "blank",
      "background": "0A0F2E",
      "transition": "fade"
    }
  }
]
```

**02-slide1-title.json:**
```json
[
  {
    "op": "add",
    "parent": "/slide[1]",
    "type": "shape",
    "props": {
      "name": "accent-line",
      "preset": "rect",
      "x": "13.5cm",
      "y": "5.8cm",
      "width": "7cm",
      "height": "0.12cm",
      "fill": "3B82F6",
      "line": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[1]",
    "type": "shape",
    "props": {
      "name": "product-name",
      "text": "NEXUS 2.0",
      "x": "5cm",
      "y": "6.5cm",
      "width": "24cm",
      "height": "4.5cm",
      "font": "Segoe UI",
      "size": "72",
      "bold": "true",
      "color": "FFFFFF",
      "align": "center",
      "fill": "none",
      "spacing": "8",
      "textGradient": "FFFFFF-3B82F6-270"
    }
  },
  {
    "op": "add",
    "parent": "/slide[1]",
    "type": "shape",
    "props": {
      "name": "tagline",
      "text": "Built for What's Next",
      "x": "5cm",
      "y": "11.2cm",
      "width": "24cm",
      "height": "1.8cm",
      "font": "Segoe UI Light",
      "size": "28",
      "bold": "false",
      "color": "3B82F6",
      "align": "center",
      "fill": "none",
      "spacing": "4"
    }
  },
  {
    "op": "add",
    "parent": "/slide[1]",
    "type": "shape",
    "props": {
      "name": "subtitle-divider",
      "preset": "rect",
      "x": "14cm",
      "y": "13.4cm",
      "width": "6cm",
      "height": "0.06cm",
      "fill": "FFFFFF",
      "opacity": "0.3",
      "line": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[1]",
    "type": "shape",
    "props": {
      "name": "roadmap-label",
      "text": "Q3 PRODUCT ROADMAP  \u00b7  2024",
      "x": "5cm",
      "y": "14cm",
      "width": "24cm",
      "height": "1cm",
      "font": "Segoe UI",
      "size": "13",
      "bold": "false",
      "color": "FFFFFF",
      "opacity": "0.5",
      "align": "center",
      "fill": "none",
      "spacing": "3"
    }
  },
  {
    "op": "add",
    "parent": "/slide[1]",
    "type": "shape",
    "props": {
      "name": "glow-circle",
      "preset": "ellipse",
      "x": "12cm",
      "y": "1.5cm",
      "width": "10cm",
      "height": "10cm",
      "fill": "3B82F6",
      "opacity": "0.06",
      "line": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[1]",
    "type": "shape",
    "props": {
      "name": "corner-dot-tl",
      "preset": "ellipse",
      "x": "1.2cm",
      "y": "1.2cm",
      "width": "0.4cm",
      "height": "0.4cm",
      "fill": "3B82F6",
      "line": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[1]",
    "type": "shape",
    "props": {
      "name": "corner-dot-br",
      "preset": "ellipse",
      "x": "32.1cm",
      "y": "17.4cm",
      "width": "0.4cm",
      "height": "0.4cm",
      "fill": "3B82F6",
      "line": "none"
    }
  }
]
```

**03-slide2-timeline.json:**
```json
[
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "slide-label",
      "text": "PRODUCT ROADMAP",
      "x": "2cm",
      "y": "1cm",
      "width": "30cm",
      "height": "0.9cm",
      "font": "Segoe UI",
      "size": "11",
      "bold": "false",
      "color": "3B82F6",
      "align": "center",
      "fill": "none",
      "spacing": "5"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "slide-title",
      "text": "Q1 \u2014 Q4 Timeline",
      "x": "2cm",
      "y": "1.9cm",
      "width": "30cm",
      "height": "2cm",
      "font": "Segoe UI",
      "size": "40",
      "bold": "true",
      "color": "FFFFFF",
      "align": "center",
      "fill": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "timeline-bar",
      "preset": "rect",
      "x": "2.5cm",
      "y": "9.3cm",
      "width": "29cm",
      "height": "0.18cm",
      "fill": "3B82F6",
      "opacity": "0.4",
      "line": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "node-q1",
      "preset": "ellipse",
      "x": "4.3cm",
      "y": "8.6cm",
      "width": "1.4cm",
      "height": "1.4cm",
      "fill": "3B82F6",
      "line": "none",
      "glow": "3B82F6"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "node-q2",
      "preset": "ellipse",
      "x": "11.3cm",
      "y": "8.6cm",
      "width": "1.4cm",
      "height": "1.4cm",
      "fill": "3B82F6",
      "line": "none",
      "glow": "3B82F6"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "node-q3",
      "preset": "ellipse",
      "x": "18.3cm",
      "y": "8.6cm",
      "width": "1.4cm",
      "height": "1.4cm",
      "fill": "3B82F6",
      "line": "none",
      "glow": "3B82F6"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "node-q4",
      "preset": "ellipse",
      "x": "25.3cm",
      "y": "8.6cm",
      "width": "1.4cm",
      "height": "1.4cm",
      "fill": "3B82F6",
      "line": "none",
      "glow": "3B82F6"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "label-q1",
      "text": "Q1",
      "x": "3.8cm",
      "y": "10.4cm",
      "width": "2.4cm",
      "height": "0.8cm",
      "font": "Segoe UI",
      "size": "18",
      "bold": "true",
      "color": "3B82F6",
      "align": "center",
      "fill": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "label-q2",
      "text": "Q2",
      "x": "10.8cm",
      "y": "10.4cm",
      "width": "2.4cm",
      "height": "0.8cm",
      "font": "Segoe UI",
      "size": "18",
      "bold": "true",
      "color": "3B82F6",
      "align": "center",
      "fill": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "label-q3",
      "text": "Q3",
      "x": "17.8cm",
      "y": "10.4cm",
      "width": "2.4cm",
      "height": "0.8cm",
      "font": "Segoe UI",
      "size": "18",
      "bold": "true",
      "color": "3B82F6",
      "align": "center",
      "fill": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "label-q4",
      "text": "Q4",
      "x": "24.8cm",
      "y": "10.4cm",
      "width": "2.4cm",
      "height": "0.8cm",
      "font": "Segoe UI",
      "size": "18",
      "bold": "true",
      "color": "3B82F6",
      "align": "center",
      "fill": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "milestone-q1",
      "text": "Foundation\nSmart Sync Beta\nCore Infrastructure",
      "x": "2.5cm",
      "y": "5.5cm",
      "width": "5cm",
      "height": "2.8cm",
      "font": "Segoe UI",
      "size": "11",
      "bold": "false",
      "color": "FFFFFF",
      "align": "center",
      "fill": "none",
      "opacity": "0.8"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "milestone-q2",
      "text": "Momentum\nAutoDraft Launch\nAPI v2 Release",
      "x": "9.5cm",
      "y": "5.5cm",
      "width": "5cm",
      "height": "2.8cm",
      "font": "Segoe UI",
      "size": "11",
      "bold": "false",
      "color": "FFFFFF",
      "align": "center",
      "fill": "none",
      "opacity": "0.8"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "milestone-q3",
      "text": "Acceleration\nLiveBoard GA\nEnterprise Tier",
      "x": "16.5cm",
      "y": "5.5cm",
      "width": "5cm",
      "height": "2.8cm",
      "font": "Segoe UI",
      "size": "11",
      "bold": "false",
      "color": "FFFFFF",
      "align": "center",
      "fill": "none",
      "opacity": "0.8"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "milestone-q4",
      "text": "Scale\nNexus 2.0 Full GA\nGlobal Rollout",
      "x": "23.5cm",
      "y": "5.5cm",
      "width": "5cm",
      "height": "2.8cm",
      "font": "Segoe UI",
      "size": "11",
      "bold": "false",
      "color": "FFFFFF",
      "align": "center",
      "fill": "none",
      "opacity": "0.8"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "connector-q1",
      "preset": "rect",
      "x": "4.95cm",
      "y": "8.3cm",
      "width": "0.1cm",
      "height": "0.6cm",
      "fill": "3B82F6",
      "opacity": "0.5",
      "line": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "connector-q2",
      "preset": "rect",
      "x": "11.95cm",
      "y": "8.3cm",
      "width": "0.1cm",
      "height": "0.6cm",
      "fill": "3B82F6",
      "opacity": "0.5",
      "line": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "connector-q3",
      "preset": "rect",
      "x": "18.95cm",
      "y": "8.3cm",
      "width": "0.1cm",
      "height": "0.6cm",
      "fill": "3B82F6",
      "opacity": "0.5",
      "line": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "connector-q4",
      "preset": "rect",
      "x": "25.95cm",
      "y": "8.3cm",
      "width": "0.1cm",
      "height": "0.6cm",
      "fill": "3B82F6",
      "opacity": "0.5",
      "line": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "bottom-caption",
      "text": "Click a milestone to explore each feature \u2192",
      "x": "2cm",
      "y": "16.8cm",
      "width": "30cm",
      "height": "0.8cm",
      "font": "Segoe UI",
      "size": "11",
      "bold": "false",
      "color": "3B82F6",
      "align": "center",
      "fill": "none",
      "opacity": "0.7"
    }
  }
]
```

**04-slide3-smartsync.json:**
```json
[
  {
    "op": "add",
    "parent": "/slide[3]",
    "type": "shape",
    "props": {
      "name": "bg-glow",
      "preset": "ellipse",
      "x": "-3cm",
      "y": "-3cm",
      "width": "20cm",
      "height": "20cm",
      "fill": "3B82F6",
      "opacity": "0.08",
      "line": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[3]",
    "type": "shape",
    "props": {
      "name": "feature-badge",
      "preset": "roundRect",
      "x": "2cm",
      "y": "1.8cm",
      "width": "4.5cm",
      "height": "0.8cm",
      "fill": "3B82F6",
      "line": "none",
      "text": "FEATURE SPOTLIGHT",
      "font": "Segoe UI",
      "size": "10",
      "bold": "true",
      "color": "FFFFFF",
      "align": "center"
    }
  },
  {
    "op": "add",
    "parent": "/slide[3]",
    "type": "shape",
    "props": {
      "name": "feature-title",
      "text": "Smart Sync",
      "x": "2cm",
      "y": "3cm",
      "width": "18cm",
      "height": "3.5cm",
      "font": "Segoe UI",
      "size": "60",
      "bold": "true",
      "color": "FFFFFF",
      "align": "left",
      "fill": "none",
      "textGradient": "FFFFFF-3B82F6"
    }
  },
  {
    "op": "add",
    "parent": "/slide[3]",
    "type": "shape",
    "props": {
      "name": "feature-tagline",
      "text": "Real-time sync across every device, every workspace.",
      "x": "2cm",
      "y": "6.8cm",
      "width": "18cm",
      "height": "1.2cm",
      "font": "Segoe UI Light",
      "size": "18",
      "bold": "false",
      "color": "3B82F6",
      "align": "left",
      "fill": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[3]",
    "type": "shape",
    "props": {
      "name": "divider-line",
      "preset": "rect",
      "x": "2cm",
      "y": "8.3cm",
      "width": "14cm",
      "height": "0.06cm",
      "fill": "3B82F6",
      "opacity": "0.4",
      "line": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[3]",
    "type": "shape",
    "props": {
      "name": "bullet-1",
      "text": "Instant conflict-free sync across 10,000+ endpoints",
      "x": "2cm",
      "y": "9cm",
      "width": "18cm",
      "height": "1cm",
      "font": "Segoe UI",
      "size": "15",
      "bold": "false",
      "color": "FFFFFF",
      "align": "left",
      "fill": "none",
      "list": "arrow"
    }
  },
  {
    "op": "add",
    "parent": "/slide[3]",
    "type": "shape",
    "props": {
      "name": "bullet-2",
      "text": "Offline-first architecture \u2014 works without internet",
      "x": "2cm",
      "y": "10.3cm",
      "width": "18cm",
      "height": "1cm",
      "font": "Segoe UI",
      "size": "15",
      "bold": "false",
      "color": "FFFFFF",
      "align": "left",
      "fill": "none",
      "list": "arrow"
    }
  },
  {
    "op": "add",
    "parent": "/slide[3]",
    "type": "shape",
    "props": {
      "name": "bullet-3",
      "text": "End-to-end encryption, zero-trust security model",
      "x": "2cm",
      "y": "11.6cm",
      "width": "18cm",
      "height": "1cm",
      "font": "Segoe UI",
      "size": "15",
      "bold": "false",
      "color": "FFFFFF",
      "align": "left",
      "fill": "none",
      "list": "arrow"
    }
  },
  {
    "op": "add",
    "parent": "/slide[3]",
    "type": "shape",
    "props": {
      "name": "stat-box-1",
      "preset": "roundRect",
      "x": "22cm",
      "y": "3.5cm",
      "width": "9.5cm",
      "height": "5.5cm",
      "gradient": "1A2460-0A0F2E-270",
      "line": "3B82F6",
      "lineWidth": "1.5"
    }
  },
  {
    "op": "add",
    "parent": "/slide[3]",
    "type": "shape",
    "props": {
      "name": "stat-number",
      "text": "10ms",
      "x": "22cm",
      "y": "4cm",
      "width": "9.5cm",
      "height": "2.5cm",
      "font": "Segoe UI",
      "size": "52",
      "bold": "true",
      "color": "3B82F6",
      "align": "center",
      "fill": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[3]",
    "type": "shape",
    "props": {
      "name": "stat-label",
      "text": "Average Sync Latency",
      "x": "22cm",
      "y": "6.5cm",
      "width": "9.5cm",
      "height": "1cm",
      "font": "Segoe UI",
      "size": "13",
      "bold": "false",
      "color": "FFFFFF",
      "align": "center",
      "fill": "none",
      "opacity": "0.7"
    }
  },
  {
    "op": "add",
    "parent": "/slide[3]",
    "type": "shape",
    "props": {
      "name": "stat-box-2",
      "preset": "roundRect",
      "x": "22cm",
      "y": "10cm",
      "width": "9.5cm",
      "height": "5.5cm",
      "gradient": "1A2460-0A0F2E-270",
      "line": "3B82F6",
      "lineWidth": "1.5"
    }
  },
  {
    "op": "add",
    "parent": "/slide[3]",
    "type": "shape",
    "props": {
      "name": "stat-number-2",
      "text": "99.99%",
      "x": "22cm",
      "y": "10.5cm",
      "width": "9.5cm",
      "height": "2.5cm",
      "font": "Segoe UI",
      "size": "44",
      "bold": "true",
      "color": "3B82F6",
      "align": "center",
      "fill": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[3]",
    "type": "shape",
    "props": {
      "name": "stat-label-2",
      "text": "Uptime SLA Guarantee",
      "x": "22cm",
      "y": "13cm",
      "width": "9.5cm",
      "height": "1cm",
      "font": "Segoe UI",
      "size": "13",
      "bold": "false",
      "color": "FFFFFF",
      "align": "center",
      "fill": "none",
      "opacity": "0.7"
    }
  },
  {
    "op": "add",
    "parent": "/slide[3]",
    "type": "shape",
    "props": {
      "name": "quarter-tag",
      "text": "Q1 MILESTONE",
      "x": "2cm",
      "y": "16.5cm",
      "width": "8cm",
      "height": "0.8cm",
      "font": "Segoe UI",
      "size": "11",
      "bold": "false",
      "color": "3B82F6",
      "align": "left",
      "fill": "none",
      "opacity": "0.6",
      "spacing": "3"
    }
  }
]
```

**05-slide4-autodraft.json:**
```json
[
  {
    "op": "add",
    "parent": "/slide[4]",
    "type": "shape",
    "props": {
      "name": "bg-glow",
      "preset": "ellipse",
      "x": "18cm",
      "y": "-2cm",
      "width": "18cm",
      "height": "18cm",
      "fill": "3B82F6",
      "opacity": "0.07",
      "line": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[4]",
    "type": "shape",
    "props": {
      "name": "feature-badge",
      "preset": "roundRect",
      "x": "2cm",
      "y": "1.8cm",
      "width": "4.5cm",
      "height": "0.8cm",
      "fill": "3B82F6",
      "line": "none",
      "text": "FEATURE SPOTLIGHT",
      "font": "Segoe UI",
      "size": "10",
      "bold": "true",
      "color": "FFFFFF",
      "align": "center"
    }
  },
  {
    "op": "add",
    "parent": "/slide[4]",
    "type": "shape",
    "props": {
      "name": "feature-title",
      "text": "AutoDraft",
      "x": "2cm",
      "y": "3cm",
      "width": "18cm",
      "height": "3.5cm",
      "font": "Segoe UI",
      "size": "60",
      "bold": "true",
      "color": "FFFFFF",
      "align": "left",
      "fill": "none",
      "textGradient": "FFFFFF-3B82F6"
    }
  },
  {
    "op": "add",
    "parent": "/slide[4]",
    "type": "shape",
    "props": {
      "name": "feature-tagline",
      "text": "AI-powered drafting that writes with you, not for you.",
      "x": "2cm",
      "y": "6.8cm",
      "width": "18cm",
      "height": "1.2cm",
      "font": "Segoe UI Light",
      "size": "18",
      "bold": "false",
      "color": "3B82F6",
      "align": "left",
      "fill": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[4]",
    "type": "shape",
    "props": {
      "name": "divider-line",
      "preset": "rect",
      "x": "2cm",
      "y": "8.3cm",
      "width": "14cm",
      "height": "0.06cm",
      "fill": "3B82F6",
      "opacity": "0.4",
      "line": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[4]",
    "type": "shape",
    "props": {
      "name": "bullet-1",
      "text": "Context-aware suggestions from your entire workspace",
      "x": "2cm",
      "y": "9cm",
      "width": "18cm",
      "height": "1cm",
      "font": "Segoe UI",
      "size": "15",
      "bold": "false",
      "color": "FFFFFF",
      "align": "left",
      "fill": "none",
      "list": "arrow"
    }
  },
  {
    "op": "add",
    "parent": "/slide[4]",
    "type": "shape",
    "props": {
      "name": "bullet-2",
      "text": "Adaptive voice model \u2014 learns your writing style",
      "x": "2cm",
      "y": "10.3cm",
      "width": "18cm",
      "height": "1cm",
      "font": "Segoe UI",
      "size": "15",
      "bold": "false",
      "color": "FFFFFF",
      "align": "left",
      "fill": "none",
      "list": "arrow"
    }
  },
  {
    "op": "add",
    "parent": "/slide[4]",
    "type": "shape",
    "props": {
      "name": "bullet-3",
      "text": "Multi-format output: email, docs, reports, code",
      "x": "2cm",
      "y": "11.6cm",
      "width": "18cm",
      "height": "1cm",
      "font": "Segoe UI",
      "size": "15",
      "bold": "false",
      "color": "FFFFFF",
      "align": "left",
      "fill": "none",
      "list": "arrow"
    }
  },
  {
    "op": "add",
    "parent": "/slide[4]",
    "type": "shape",
    "props": {
      "name": "stat-box-1",
      "preset": "roundRect",
      "x": "22cm",
      "y": "3.5cm",
      "width": "9.5cm",
      "height": "5.5cm",
      "gradient": "1A2460-0A0F2E-270",
      "line": "3B82F6",
      "lineWidth": "1.5"
    }
  },
  {
    "op": "add",
    "parent": "/slide[4]",
    "type": "shape",
    "props": {
      "name": "stat-number",
      "text": "3\u00d7",
      "x": "22cm",
      "y": "4cm",
      "width": "9.5cm",
      "height": "2.5cm",
      "font": "Segoe UI",
      "size": "56",
      "bold": "true",
      "color": "3B82F6",
      "align": "center",
      "fill": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[4]",
    "type": "shape",
    "props": {
      "name": "stat-label",
      "text": "Faster First Draft",
      "x": "22cm",
      "y": "6.5cm",
      "width": "9.5cm",
      "height": "1cm",
      "font": "Segoe UI",
      "size": "13",
      "bold": "false",
      "color": "FFFFFF",
      "align": "center",
      "fill": "none",
      "opacity": "0.7"
    }
  },
  {
    "op": "add",
    "parent": "/slide[4]",
    "type": "shape",
    "props": {
      "name": "stat-box-2",
      "preset": "roundRect",
      "x": "22cm",
      "y": "10cm",
      "width": "9.5cm",
      "height": "5.5cm",
      "gradient": "1A2460-0A0F2E-270",
      "line": "3B82F6",
      "lineWidth": "1.5"
    }
  },
  {
    "op": "add",
    "parent": "/slide[4]",
    "type": "shape",
    "props": {
      "name": "stat-number-2",
      "text": "40%",
      "x": "22cm",
      "y": "10.5cm",
      "width": "9.5cm",
      "height": "2.5cm",
      "font": "Segoe UI",
      "size": "52",
      "bold": "true",
      "color": "3B82F6",
      "align": "center",
      "fill": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[4]",
    "type": "shape",
    "props": {
      "name": "stat-label-2",
      "text": "Reduction in Edit Cycles",
      "x": "22cm",
      "y": "13cm",
      "width": "9.5cm",
      "height": "1cm",
      "font": "Segoe UI",
      "size": "13",
      "bold": "false",
      "color": "FFFFFF",
      "align": "center",
      "fill": "none",
      "opacity": "0.7"
    }
  },
  {
    "op": "add",
    "parent": "/slide[4]",
    "type": "shape",
    "props": {
      "name": "quarter-tag",
      "text": "Q2 MILESTONE",
      "x": "2cm",
      "y": "16.5cm",
      "width": "8cm",
      "height": "0.8cm",
      "font": "Segoe UI",
      "size": "11",
      "bold": "false",
      "color": "3B82F6",
      "align": "left",
      "fill": "none",
      "opacity": "0.6",
      "spacing": "3"
    }
  }
]
```

**06-slide5-liveboard.json:**
```json
[
  {
    "op": "add",
    "parent": "/slide[5]",
    "type": "shape",
    "props": {
      "name": "bg-glow",
      "preset": "ellipse",
      "x": "8cm",
      "y": "5cm",
      "width": "18cm",
      "height": "18cm",
      "fill": "3B82F6",
      "opacity": "0.07",
      "line": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[5]",
    "type": "shape",
    "props": {
      "name": "feature-badge",
      "preset": "roundRect",
      "x": "2cm",
      "y": "1.8cm",
      "width": "4.5cm",
      "height": "0.8cm",
      "fill": "3B82F6",
      "line": "none",
      "text": "FEATURE SPOTLIGHT",
      "font": "Segoe UI",
      "size": "10",
      "bold": "true",
      "color": "FFFFFF",
      "align": "center"
    }
  },
  {
    "op": "add",
    "parent": "/slide[5]",
    "type": "shape",
    "props": {
      "name": "feature-title",
      "text": "LiveBoard",
      "x": "2cm",
      "y": "3cm",
      "width": "18cm",
      "height": "3.5cm",
      "font": "Segoe UI",
      "size": "60",
      "bold": "true",
      "color": "FFFFFF",
      "align": "left",
      "fill": "none",
      "textGradient": "FFFFFF-3B82F6"
    }
  },
  {
    "op": "add",
    "parent": "/slide[5]",
    "type": "shape",
    "props": {
      "name": "feature-tagline",
      "text": "Live collaborative dashboards \u2014 no refresh needed.",
      "x": "2cm",
      "y": "6.8cm",
      "width": "18cm",
      "height": "1.2cm",
      "font": "Segoe UI Light",
      "size": "18",
      "bold": "false",
      "color": "3B82F6",
      "align": "left",
      "fill": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[5]",
    "type": "shape",
    "props": {
      "name": "divider-line",
      "preset": "rect",
      "x": "2cm",
      "y": "8.3cm",
      "width": "14cm",
      "height": "0.06cm",
      "fill": "3B82F6",
      "opacity": "0.4",
      "line": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[5]",
    "type": "shape",
    "props": {
      "name": "bullet-1",
      "text": "Live data widgets: charts, metrics, KPI tiles",
      "x": "2cm",
      "y": "9cm",
      "width": "18cm",
      "height": "1cm",
      "font": "Segoe UI",
      "size": "15",
      "bold": "false",
      "color": "FFFFFF",
      "align": "left",
      "fill": "none",
      "list": "arrow"
    }
  },
  {
    "op": "add",
    "parent": "/slide[5]",
    "type": "shape",
    "props": {
      "name": "bullet-2",
      "text": "250+ data source connectors out of the box",
      "x": "2cm",
      "y": "10.3cm",
      "width": "18cm",
      "height": "1cm",
      "font": "Segoe UI",
      "size": "15",
      "bold": "false",
      "color": "FFFFFF",
      "align": "left",
      "fill": "none",
      "list": "arrow"
    }
  },
  {
    "op": "add",
    "parent": "/slide[5]",
    "type": "shape",
    "props": {
      "name": "bullet-3",
      "text": "Embeddable in any app, any platform, any team",
      "x": "2cm",
      "y": "11.6cm",
      "width": "18cm",
      "height": "1cm",
      "font": "Segoe UI",
      "size": "15",
      "bold": "false",
      "color": "FFFFFF",
      "align": "left",
      "fill": "none",
      "list": "arrow"
    }
  },
  {
    "op": "add",
    "parent": "/slide[5]",
    "type": "shape",
    "props": {
      "name": "stat-box-1",
      "preset": "roundRect",
      "x": "22cm",
      "y": "3.5cm",
      "width": "9.5cm",
      "height": "5.5cm",
      "gradient": "1A2460-0A0F2E-270",
      "line": "3B82F6",
      "lineWidth": "1.5"
    }
  },
  {
    "op": "add",
    "parent": "/slide[5]",
    "type": "shape",
    "props": {
      "name": "stat-number",
      "text": "<1s",
      "x": "22cm",
      "y": "4cm",
      "width": "9.5cm",
      "height": "2.5cm",
      "font": "Segoe UI",
      "size": "56",
      "bold": "true",
      "color": "3B82F6",
      "align": "center",
      "fill": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[5]",
    "type": "shape",
    "props": {
      "name": "stat-label",
      "text": "Live Data Refresh Rate",
      "x": "22cm",
      "y": "6.5cm",
      "width": "9.5cm",
      "height": "1cm",
      "font": "Segoe UI",
      "size": "13",
      "bold": "false",
      "color": "FFFFFF",
      "align": "center",
      "fill": "none",
      "opacity": "0.7"
    }
  },
  {
    "op": "add",
    "parent": "/slide[5]",
    "type": "shape",
    "props": {
      "name": "stat-box-2",
      "preset": "roundRect",
      "x": "22cm",
      "y": "10cm",
      "width": "9.5cm",
      "height": "5.5cm",
      "gradient": "1A2460-0A0F2E-270",
      "line": "3B82F6",
      "lineWidth": "1.5"
    }
  },
  {
    "op": "add",
    "parent": "/slide[5]",
    "type": "shape",
    "props": {
      "name": "stat-number-2",
      "text": "250+",
      "x": "22cm",
      "y": "10.5cm",
      "width": "9.5cm",
      "height": "2.5cm",
      "font": "Segoe UI",
      "size": "52",
      "bold": "true",
      "color": "3B82F6",
      "align": "center",
      "fill": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[5]",
    "type": "shape",
    "props": {
      "name": "stat-label-2",
      "text": "Native Data Connectors",
      "x": "22cm",
      "y": "13cm",
      "width": "9.5cm",
      "height": "1cm",
      "font": "Segoe UI",
      "size": "13",
      "bold": "false",
      "color": "FFFFFF",
      "align": "center",
      "fill": "none",
      "opacity": "0.7"
    }
  },
  {
    "op": "add",
    "parent": "/slide[5]",
    "type": "shape",
    "props": {
      "name": "quarter-tag",
      "text": "Q3 MILESTONE",
      "x": "2cm",
      "y": "16.5cm",
      "width": "8cm",
      "height": "0.8cm",
      "font": "Segoe UI",
      "size": "11",
      "bold": "false",
      "color": "3B82F6",
      "align": "left",
      "fill": "none",
      "opacity": "0.6",
      "spacing": "3"
    }
  }
]
```

**07-slide6-closing.json:**
```json
[
  {
    "op": "add",
    "parent": "/slide[6]",
    "type": "shape",
    "props": {
      "name": "bg-glow-center",
      "preset": "ellipse",
      "x": "9cm",
      "y": "2cm",
      "width": "16cm",
      "height": "16cm",
      "fill": "3B82F6",
      "opacity": "0.1",
      "line": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[6]",
    "type": "shape",
    "props": {
      "name": "closing-eyebrow",
      "text": "NEXUS 2.0",
      "x": "3cm",
      "y": "5cm",
      "width": "28cm",
      "height": "1cm",
      "font": "Segoe UI",
      "size": "14",
      "bold": "true",
      "color": "3B82F6",
      "align": "center",
      "fill": "none",
      "spacing": "8"
    }
  },
  {
    "op": "add",
    "parent": "/slide[6]",
    "type": "shape",
    "props": {
      "name": "closing-heading-1",
      "text": "Shipping Soon.",
      "x": "3cm",
      "y": "6.3cm",
      "width": "28cm",
      "height": "3.5cm",
      "font": "Segoe UI",
      "size": "64",
      "bold": "true",
      "color": "FFFFFF",
      "align": "center",
      "fill": "none",
      "textGradient": "FFFFFF-3B82F6"
    }
  },
  {
    "op": "add",
    "parent": "/slide[6]",
    "type": "shape",
    "props": {
      "name": "closing-heading-2",
      "text": "Stay Tuned.",
      "x": "3cm",
      "y": "9.5cm",
      "width": "28cm",
      "height": "3.5cm",
      "font": "Segoe UI",
      "size": "64",
      "bold": "true",
      "color": "3B82F6",
      "align": "center",
      "fill": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[6]",
    "type": "shape",
    "props": {
      "name": "closing-divider",
      "preset": "rect",
      "x": "14cm",
      "y": "13.5cm",
      "width": "6cm",
      "height": "0.08cm",
      "fill": "3B82F6",
      "opacity": "0.5",
      "line": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[6]",
    "type": "shape",
    "props": {
      "name": "closing-sub",
      "text": "Q3 2024  \u00b7  nexus.io",
      "x": "3cm",
      "y": "14.2cm",
      "width": "28cm",
      "height": "0.9cm",
      "font": "Segoe UI",
      "size": "13",
      "bold": "false",
      "color": "FFFFFF",
      "align": "center",
      "fill": "none",
      "opacity": "0.4",
      "spacing": "3"
    }
  },
  {
    "op": "add",
    "parent": "/slide[6]",
    "type": "shape",
    "props": {
      "name": "accent-dot-l",
      "preset": "ellipse",
      "x": "1.5cm",
      "y": "9.7cm",
      "width": "0.35cm",
      "height": "0.35cm",
      "fill": "3B82F6",
      "line": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[6]",
    "type": "shape",
    "props": {
      "name": "accent-dot-r",
      "preset": "ellipse",
      "x": "32.0cm",
      "y": "9.7cm",
      "width": "0.35cm",
      "height": "0.35cm",
      "fill": "3B82F6",
      "line": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[6]",
    "type": "shape",
    "props": {
      "name": "border-top",
      "preset": "rect",
      "x": "0cm",
      "y": "0cm",
      "width": "33.87cm",
      "height": "0.2cm",
      "fill": "3B82F6",
      "line": "none"
    }
  },
  {
    "op": "add",
    "parent": "/slide[6]",
    "type": "shape",
    "props": {
      "name": "border-bottom",
      "preset": "rect",
      "x": "0cm",
      "y": "18.85cm",
      "width": "33.87cm",
      "height": "0.2cm",
      "fill": "3B82F6",
      "line": "none"
    }
  }
]
```

</details>

**User:**
> Oh wait, one more thing — can you add a subtle fade-in animation on the milestone labels on the timeline slide? Like they appear one by one instead of all at once. Sorry, forgot to mention that earlier!

**Agent** adds staggered fade-in animations to each milestone label and card:

**08-slide2-milestone-animations.json:**
```json
[
  {
    "command": "set",
    "path": "/slide[2]/shape[8]",
    "props": {
      "animation": "fade-entrance-500-click"
    }
  },
  {
    "command": "set",
    "path": "/slide[2]/shape[12]",
    "props": {
      "animation": "fade-entrance-500-after-delay=100"
    }
  },
  {
    "command": "set",
    "path": "/slide[2]/shape[9]",
    "props": {
      "animation": "fade-entrance-500-after-delay=200"
    }
  },
  {
    "command": "set",
    "path": "/slide[2]/shape[13]",
    "props": {
      "animation": "fade-entrance-500-after-delay=100"
    }
  },
  {
    "command": "set",
    "path": "/slide[2]/shape[10]",
    "props": {
      "animation": "fade-entrance-500-after-delay=200"
    }
  },
  {
    "command": "set",
    "path": "/slide[2]/shape[14]",
    "props": {
      "animation": "fade-entrance-500-after-delay=100"
    }
  },
  {
    "command": "set",
    "path": "/slide[2]/shape[11]",
    "props": {
      "animation": "fade-entrance-500-after-delay=200"
    }
  },
  {
    "command": "set",
    "path": "/slide[2]/shape[15]",
    "props": {
      "animation": "fade-entrance-500-after-delay=100"
    }
  }
]
```

---
*Based on OfficeCLI v1.0.34*
