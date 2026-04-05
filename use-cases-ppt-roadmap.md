### Build a Warm-Toned Product Roadmap for an All-Hands Meeting

> **Persona:** Product Manager | **Difficulty:** Intermediate | **Tags:** `ppt` `create` `roadmap` `tech`

Create a polished 7-slide product roadmap deck with warm coral styling, slide insertion, and clean modern layout — all from a chat conversation.

**Download:** [product-roadmap-h1-2026.pptx](use-cases/ppt/files/product-roadmap-h1-2026.pptx) · [product-roadmap-h1-2026.py](use-cases/ppt/files/product-roadmap-h1-2026.py)

![Build a Warm-Toned Product Roadmap for an All-Hands Meeting](use-cases/ppt/files/product-roadmap-screenshot.png)

**See also:** [Add Shapes](ppt-shape-add) · [Add Slides](ppt-slide-add) · [Move Elements](command-move) · [Batch Commands](command-batch) · [Create a File](command-create)

---

**User:**
> Hey, I need a PowerPoint for our all-hands next Friday — product roadmap for the next two quarters. Can you put together maybe 6 slides? Cover what we shipped last quarter, what's in progress right now, Q2 and Q3 priorities, a risks slide, and a closing "what we need from you" ask slide. Keep it clean and modern, warm coral and soft cream tones with dark charcoal text. Each slide should have a short headline and bullet points, nothing too wordy. Oh and the title slide should say "Product Roadmap — H1 2026" with my name, Jordan Mills.

**Agent** creates 6 slides with warm coral styling, headlines, and bullet points:

<details>
<summary>Show commands (46 commands)</summary>

```bash
officecli create product-roadmap-h1-2026.pptx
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
      "background": "FFF5EB",
      "transition": "fade"
    }
  },
  {
    "op": "add",
    "parent": "/",
    "type": "slide",
    "props": {
      "layout": "blank",
      "background": "FFF5EB",
      "transition": "fade"
    }
  },
  {
    "op": "add",
    "parent": "/",
    "type": "slide",
    "props": {
      "layout": "blank",
      "background": "FFF5EB",
      "transition": "fade"
    }
  },
  {
    "op": "add",
    "parent": "/",
    "type": "slide",
    "props": {
      "layout": "blank",
      "background": "FFF5EB",
      "transition": "fade"
    }
  },
  {
    "op": "add",
    "parent": "/",
    "type": "slide",
    "props": {
      "layout": "blank",
      "background": "FFF5EB",
      "transition": "fade"
    }
  },
  {
    "op": "add",
    "parent": "/",
    "type": "slide",
    "props": {
      "layout": "blank",
      "background": "FFF5EB",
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
      "name": "!!bg-bar",
      "preset": "rect",
      "fill": "E8725A",
      "line": "none",
      "x": "0cm",
      "y": "0cm",
      "width": "33.87cm",
      "height": "1.0cm"
    }
  },
  {
    "op": "add",
    "parent": "/slide[1]",
    "type": "shape",
    "props": {
      "name": "!!bottom-bar",
      "preset": "rect",
      "fill": "E8725A",
      "line": "none",
      "x": "0cm",
      "y": "18.1cm",
      "width": "33.87cm",
      "height": "0.9cm"
    }
  },
  {
    "op": "add",
    "parent": "/slide[1]",
    "type": "shape",
    "props": {
      "name": "!!title-accent",
      "preset": "rect",
      "fill": "E8725A",
      "line": "none",
      "x": "2.5cm",
      "y": "5.0cm",
      "width": "0.5cm",
      "height": "5.5cm"
    }
  },
  {
    "op": "add",
    "parent": "/slide[1]",
    "type": "shape",
    "props": {
      "name": "!!main-title",
      "text": "Product Roadmap\n\u2014 H1 2026",
      "fill": "none",
      "line": "none",
      "x": "3.5cm",
      "y": "4.8cm",
      "width": "27cm",
      "height": "6cm",
      "font": "Calibri",
      "size": "44",
      "bold": "true",
      "color": "2D2D2D",
      "align": "left",
      "valign": "center"
    }
  },
  {
    "op": "add",
    "parent": "/slide[1]",
    "type": "shape",
    "props": {
      "name": "!!presenter-name",
      "text": "Jordan Mills",
      "fill": "none",
      "line": "none",
      "x": "3.5cm",
      "y": "11.5cm",
      "width": "20cm",
      "height": "1.5cm",
      "font": "Calibri",
      "size": "20",
      "bold": "false",
      "color": "E8725A",
      "align": "left",
      "valign": "center"
    }
  },
  {
    "op": "add",
    "parent": "/slide[1]",
    "type": "shape",
    "props": {
      "name": "!!date-label",
      "text": "All-Hands  \u00b7  April 11, 2026",
      "fill": "none",
      "line": "none",
      "x": "3.5cm",
      "y": "13.0cm",
      "width": "20cm",
      "height": "1.2cm",
      "font": "Calibri",
      "size": "14",
      "bold": "false",
      "color": "2D2D2D",
      "align": "left",
      "valign": "center"
    }
  }
]
```

**03-slide2-shipped.json:**
```json
[
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "!!top-bar",
      "preset": "rect",
      "fill": "E8725A",
      "line": "none",
      "x": "0cm",
      "y": "0cm",
      "width": "33.87cm",
      "height": "0.7cm"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "!!slide-label",
      "text": "01",
      "fill": "none",
      "line": "none",
      "x": "29.0cm",
      "y": "0.9cm",
      "width": "3.5cm",
      "height": "1.2cm",
      "font": "Calibri",
      "size": "18",
      "bold": "true",
      "color": "E8725A",
      "align": "right",
      "valign": "center"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "!!headline",
      "text": "What We Shipped",
      "fill": "none",
      "line": "none",
      "x": "2.5cm",
      "y": "1.5cm",
      "width": "28cm",
      "height": "2.2cm",
      "font": "Calibri",
      "size": "36",
      "bold": "true",
      "color": "2D2D2D",
      "align": "left",
      "valign": "center"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "!!divider",
      "preset": "rect",
      "fill": "E8725A",
      "line": "none",
      "x": "2.5cm",
      "y": "3.8cm",
      "width": "4.0cm",
      "height": "0.2cm"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "!!sub-label",
      "text": "Q1 2026 Highlights",
      "fill": "none",
      "line": "none",
      "x": "2.5cm",
      "y": "4.1cm",
      "width": "20cm",
      "height": "1.1cm",
      "font": "Calibri",
      "size": "14",
      "bold": "false",
      "color": "E8725A",
      "align": "left",
      "valign": "center"
    }
  },
  {
    "op": "add",
    "parent": "/slide[2]",
    "type": "shape",
    "props": {
      "name": "!!bullets",
      "text": "Launched v2.0 of the core platform \u2014 40% faster load times\nShipped self-serve onboarding flow (reduced CS tickets by 30%)\nRolled out real-time collaboration to all paid tiers\nDelivered new analytics dashboard with export support\nCompleted full SOC 2 Type II audit",
      "fill": "none",
      "line": "none",
      "x": "2.5cm",
      "y": "5.4cm",
      "width": "28cm",
      "height": "10cm",
      "font": "Calibri",
      "size": "18",
      "bold": "false",
      "color": "2D2D2D",
      "align": "left",
      "valign": "top",
      "list": "bullet",
      "spaceBefore": "6"
    }
  }
]
```

**04-slide3-inprogress.json:**
```json
[
  {
    "op": "add",
    "parent": "/slide[3]",
    "type": "shape",
    "props": {
      "name": "!!top-bar",
      "preset": "rect",
      "fill": "E8725A",
      "line": "none",
      "x": "0cm",
      "y": "0cm",
      "width": "33.87cm",
      "height": "0.7cm"
    }
  },
  {
    "op": "add",
    "parent": "/slide[3]",
    "type": "shape",
    "props": {
      "name": "!!slide-label",
      "text": "02",
      "fill": "none",
      "line": "none",
      "x": "29.0cm",
      "y": "0.9cm",
      "width": "3.5cm",
      "height": "1.2cm",
      "font": "Calibri",
      "size": "18",
      "bold": "true",
      "color": "E8725A",
      "align": "right",
      "valign": "center"
    }
  },
  {
    "op": "add",
    "parent": "/slide[3]",
    "type": "shape",
    "props": {
      "name": "!!headline",
      "text": "In Progress Right Now",
      "fill": "none",
      "line": "none",
      "x": "2.5cm",
      "y": "1.5cm",
      "width": "28cm",
      "height": "2.2cm",
      "font": "Calibri",
      "size": "36",
      "bold": "true",
      "color": "2D2D2D",
      "align": "left",
      "valign": "center"
    }
  },
  {
    "op": "add",
    "parent": "/slide[3]",
    "type": "shape",
    "props": {
      "name": "!!divider",
      "preset": "rect",
      "fill": "E8725A",
      "line": "none",
      "x": "2.5cm",
      "y": "3.8cm",
      "width": "4.0cm",
      "height": "0.2cm"
    }
  },
  {
    "op": "add",
    "parent": "/slide[3]",
    "type": "shape",
    "props": {
      "name": "!!sub-label",
      "text": "Active work \u2014 targeting Q2 delivery",
      "fill": "none",
      "line": "none",
      "x": "2.5cm",
      "y": "4.1cm",
      "width": "25cm",
      "height": "1.1cm",
      "font": "Calibri",
      "size": "14",
      "bold": "false",
      "color": "E8725A",
      "align": "left",
      "valign": "center"
    }
  },
  {
    "op": "add",
    "parent": "/slide[3]",
    "type": "shape",
    "props": {
      "name": "!!bullets",
      "text": "Mobile app redesign \u2014 Beta in testing with 200 users\nAI-assisted search powered by LLM embeddings (60% complete)\nEnterprise SSO / SAML support \u2014 engineering underway\nRefactored permissions model for org-level access control\nNotification center overhaul \u2014 design finalized, dev in sprint",
      "fill": "none",
      "line": "none",
      "x": "2.5cm",
      "y": "5.4cm",
      "width": "28cm",
      "height": "10cm",
      "font": "Calibri",
      "size": "18",
      "bold": "false",
      "color": "2D2D2D",
      "align": "left",
      "valign": "top",
      "list": "bullet",
      "spaceBefore": "6"
    }
  }
]
```

**05-slide4-q2.json:**
```json
[
  {
    "op": "add",
    "parent": "/slide[4]",
    "type": "shape",
    "props": {
      "name": "!!top-bar",
      "preset": "rect",
      "fill": "E8725A",
      "line": "none",
      "x": "0cm",
      "y": "0cm",
      "width": "33.87cm",
      "height": "0.7cm"
    }
  },
  {
    "op": "add",
    "parent": "/slide[4]",
    "type": "shape",
    "props": {
      "name": "!!slide-label",
      "text": "03",
      "fill": "none",
      "line": "none",
      "x": "29.0cm",
      "y": "0.9cm",
      "width": "3.5cm",
      "height": "1.2cm",
      "font": "Calibri",
      "size": "18",
      "bold": "true",
      "color": "E8725A",
      "align": "right",
      "valign": "center"
    }
  },
  {
    "op": "add",
    "parent": "/slide[4]",
    "type": "shape",
    "props": {
      "name": "!!headline",
      "text": "Q2 Priorities",
      "fill": "none",
      "line": "none",
      "x": "2.5cm",
      "y": "1.5cm",
      "width": "28cm",
      "height": "2.2cm",
      "font": "Calibri",
      "size": "36",
      "bold": "true",
      "color": "2D2D2D",
      "align": "left",
      "valign": "center"
    }
  },
  {
    "op": "add",
    "parent": "/slide[4]",
    "type": "shape",
    "props": {
      "name": "!!divider",
      "preset": "rect",
      "fill": "E8725A",
      "line": "none",
      "x": "2.5cm",
      "y": "3.8cm",
      "width": "4.0cm",
      "height": "0.2cm"
    }
  },
  {
    "op": "add",
    "parent": "/slide[4]",
    "type": "shape",
    "props": {
      "name": "!!sub-label",
      "text": "April \u2013 June 2026",
      "fill": "none",
      "line": "none",
      "x": "2.5cm",
      "y": "4.1cm",
      "width": "20cm",
      "height": "1.1cm",
      "font": "Calibri",
      "size": "14",
      "bold": "false",
      "color": "E8725A",
      "align": "left",
      "valign": "center"
    }
  },
  {
    "op": "add",
    "parent": "/slide[4]",
    "type": "shape",
    "props": {
      "name": "!!bullets",
      "text": "GA launch of mobile app redesign\nShip AI-assisted search to all users\nEnterprise tier GA \u2014 SSO, SAML, advanced audit logs\nIntegrations marketplace: Slack, Jira, Salesforce connectors\nIn-app usage analytics for customer admins",
      "fill": "none",
      "line": "none",
      "x": "2.5cm",
      "y": "5.4cm",
      "width": "28cm",
      "height": "10cm",
      "font": "Calibri",
      "size": "18",
      "bold": "false",
      "color": "2D2D2D",
      "align": "left",
      "valign": "top",
      "list": "bullet",
      "spaceBefore": "6"
    }
  }
]
```

**06-slide5-q3.json:**
```json
[
  {
    "op": "add",
    "parent": "/slide[5]",
    "type": "shape",
    "props": {
      "name": "!!top-bar",
      "preset": "rect",
      "fill": "E8725A",
      "line": "none",
      "x": "0cm",
      "y": "0cm",
      "width": "33.87cm",
      "height": "0.7cm"
    }
  },
  {
    "op": "add",
    "parent": "/slide[5]",
    "type": "shape",
    "props": {
      "name": "!!slide-label",
      "text": "04",
      "fill": "none",
      "line": "none",
      "x": "29.0cm",
      "y": "0.9cm",
      "width": "3.5cm",
      "height": "1.2cm",
      "font": "Calibri",
      "size": "18",
      "bold": "true",
      "color": "E8725A",
      "align": "right",
      "valign": "center"
    }
  },
  {
    "op": "add",
    "parent": "/slide[5]",
    "type": "shape",
    "props": {
      "name": "!!headline",
      "text": "Q3 Priorities",
      "fill": "none",
      "line": "none",
      "x": "2.5cm",
      "y": "1.5cm",
      "width": "28cm",
      "height": "2.2cm",
      "font": "Calibri",
      "size": "36",
      "bold": "true",
      "color": "2D2D2D",
      "align": "left",
      "valign": "center"
    }
  },
  {
    "op": "add",
    "parent": "/slide[5]",
    "type": "shape",
    "props": {
      "name": "!!divider",
      "preset": "rect",
      "fill": "E8725A",
      "line": "none",
      "x": "2.5cm",
      "y": "3.8cm",
      "width": "4.0cm",
      "height": "0.2cm"
    }
  },
  {
    "op": "add",
    "parent": "/slide[5]",
    "type": "shape",
    "props": {
      "name": "!!sub-label",
      "text": "July \u2013 September 2026",
      "fill": "none",
      "line": "none",
      "x": "2.5cm",
      "y": "4.1cm",
      "width": "20cm",
      "height": "1.1cm",
      "font": "Calibri",
      "size": "14",
      "bold": "false",
      "color": "E8725A",
      "align": "left",
      "valign": "center"
    }
  },
  {
    "op": "add",
    "parent": "/slide[5]",
    "type": "shape",
    "props": {
      "name": "!!bullets",
      "text": "Advanced reporting suite \u2014 custom dashboards and scheduled exports\nAPI v3 public release with improved rate limits and webhooks\nAutomation builder \u2014 no-code workflow triggers\nExpanded data residency options (EU, APAC)\nCustomer portal for self-serve billing, plans, and seat management",
      "fill": "none",
      "line": "none",
      "x": "2.5cm",
      "y": "5.4cm",
      "width": "28cm",
      "height": "10cm",
      "font": "Calibri",
      "size": "18",
      "bold": "false",
      "color": "2D2D2D",
      "align": "left",
      "valign": "top",
      "list": "bullet",
      "spaceBefore": "6"
    }
  }
]
```

**07-slide6-risks-ask.json:**
```json
[
  {
    "op": "add",
    "parent": "/slide[6]",
    "type": "shape",
    "props": {
      "name": "!!top-bar-left",
      "preset": "rect",
      "fill": "E8725A",
      "line": "none",
      "x": "0cm",
      "y": "0cm",
      "width": "16.5cm",
      "height": "0.7cm"
    }
  },
  {
    "op": "add",
    "parent": "/slide[6]",
    "type": "shape",
    "props": {
      "name": "!!top-bar-right",
      "preset": "rect",
      "fill": "2D2D2D",
      "line": "none",
      "x": "16.87cm",
      "y": "0cm",
      "width": "17.0cm",
      "height": "0.7cm"
    }
  },
  {
    "op": "add",
    "parent": "/slide[6]",
    "type": "shape",
    "props": {
      "name": "!!left-panel-bg",
      "preset": "rect",
      "fill": "FDEEE4",
      "line": "none",
      "x": "0cm",
      "y": "0.7cm",
      "width": "16.5cm",
      "height": "18.3cm"
    }
  },
  {
    "op": "add",
    "parent": "/slide[6]",
    "type": "shape",
    "props": {
      "name": "!!left-headline",
      "text": "Risks & Watch Items",
      "fill": "none",
      "line": "none",
      "x": "1.2cm",
      "y": "1.5cm",
      "width": "14cm",
      "height": "2.0cm",
      "font": "Calibri",
      "size": "26",
      "bold": "true",
      "color": "2D2D2D",
      "align": "left",
      "valign": "center"
    }
  },
  {
    "op": "add",
    "parent": "/slide[6]",
    "type": "shape",
    "props": {
      "name": "!!left-divider",
      "preset": "rect",
      "fill": "E8725A",
      "line": "none",
      "x": "1.2cm",
      "y": "3.6cm",
      "width": "3.0cm",
      "height": "0.2cm"
    }
  },
  {
    "op": "add",
    "parent": "/slide[6]",
    "type": "shape",
    "props": {
      "name": "!!left-bullets",
      "text": "Mobile launch timeline tight \u2014 dependency on iOS review\nAI search infra costs may exceed Q2 budget estimate\nEnterprise deals blocked pending SOC 2 certificate delivery\nKey backend engineer on leave in May\nCompetitor launching similar automation features in Q2",
      "fill": "none",
      "line": "none",
      "x": "1.2cm",
      "y": "4.1cm",
      "width": "14.5cm",
      "height": "12cm",
      "font": "Calibri",
      "size": "16",
      "bold": "false",
      "color": "2D2D2D",
      "align": "left",
      "valign": "top",
      "list": "bullet",
      "spaceBefore": "5"
    }
  },
  {
    "op": "add",
    "parent": "/slide[6]",
    "type": "shape",
    "props": {
      "name": "!!right-headline",
      "text": "What We Need From You",
      "fill": "none",
      "line": "none",
      "x": "18.0cm",
      "y": "1.5cm",
      "width": "14cm",
      "height": "2.0cm",
      "font": "Calibri",
      "size": "26",
      "bold": "true",
      "color": "2D2D2D",
      "align": "left",
      "valign": "center"
    }
  },
  {
    "op": "add",
    "parent": "/slide[6]",
    "type": "shape",
    "props": {
      "name": "!!right-divider",
      "preset": "rect",
      "fill": "2D2D2D",
      "line": "none",
      "x": "18.0cm",
      "y": "3.6cm",
      "width": "3.0cm",
      "height": "0.2cm"
    }
  },
  {
    "op": "add",
    "parent": "/slide[6]",
    "type": "shape",
    "props": {
      "name": "!!right-bullets",
      "text": "Approve headcount: 2 additional engineers for Q3 automation work\nAlign on Enterprise GA date \u2014 need exec sign-off by April 18\nChampion AI search rollout internally before external announcement\nHelp unblock the SOC 2 certificate handoff with Legal\nShare roadmap externally \u2014 we need your customer intros for beta",
      "fill": "none",
      "line": "none",
      "x": "18.0cm",
      "y": "4.1cm",
      "width": "14.5cm",
      "height": "12cm",
      "font": "Calibri",
      "size": "16",
      "bold": "false",
      "color": "2D2D2D",
      "align": "left",
      "valign": "top",
      "list": "bullet",
      "spaceBefore": "5"
    }
  }
]
```

</details>

**User:**
> Actually, can you add a slide right after the title — just a quick "How We Prioritize" slide? Three bullets explaining our prioritization framework. Slot it in as slide 2.

**Agent** adds a new slide and moves it to position 2:

**08-slide-how-we-prioritize.json:**
```json
[
  {
    "op": "add",
    "parent": "/",
    "type": "slide",
    "props": {
      "background": "FFF8F0"
    }
  }
]
```

**09-slide-prioritize-content.json:**
```json
[
  {
    "op": "add",
    "parent": "/slide[7]",
    "type": "shape",
    "props": {
      "name": "!!top-bar",
      "preset": "rect",
      "fill": "E8725A",
      "line": "none",
      "x": "0cm",
      "y": "0cm",
      "width": "33.87cm",
      "height": "0.7cm"
    }
  },
  {
    "op": "add",
    "parent": "/slide[7]",
    "type": "shape",
    "props": {
      "name": "!!slide-label",
      "text": "00",
      "fill": "none",
      "line": "none",
      "x": "29.0cm",
      "y": "0.9cm",
      "width": "3.5cm",
      "height": "1.2cm",
      "font": "Calibri",
      "size": "18",
      "bold": "true",
      "color": "E8725A",
      "align": "right",
      "valign": "center"
    }
  },
  {
    "op": "add",
    "parent": "/slide[7]",
    "type": "shape",
    "props": {
      "name": "!!headline",
      "text": "How We Prioritize",
      "fill": "none",
      "line": "none",
      "x": "2.5cm",
      "y": "1.5cm",
      "width": "28cm",
      "height": "2.2cm",
      "font": "Calibri",
      "size": "36",
      "bold": "true",
      "color": "2D2D2D",
      "align": "left",
      "valign": "center"
    }
  },
  {
    "op": "add",
    "parent": "/slide[7]",
    "type": "shape",
    "props": {
      "name": "!!divider",
      "preset": "rect",
      "fill": "E8725A",
      "line": "none",
      "x": "2.5cm",
      "y": "3.8cm",
      "width": "4.0cm",
      "height": "0.2cm"
    }
  },
  {
    "op": "add",
    "parent": "/slide[7]",
    "type": "shape",
    "props": {
      "name": "!!sub-label",
      "text": "Our Prioritization Framework",
      "fill": "none",
      "line": "none",
      "x": "2.5cm",
      "y": "4.1cm",
      "width": "20cm",
      "height": "1.1cm",
      "font": "Calibri",
      "size": "14",
      "bold": "false",
      "color": "E8725A",
      "align": "left",
      "valign": "center"
    }
  },
  {
    "op": "add",
    "parent": "/slide[7]",
    "type": "shape",
    "props": {
      "name": "!!bullets",
      "text": "Customer impact first \u2014 we score every initiative by reach, urgency, and direct revenue or retention value before committing engineering time\nStrategic alignment \u2014 work must map to at least one of our three pillars: growth, reliability, or ecosystem expansion\nCapacity-weighted sequencing \u2014 we size work against realistic team bandwidth and sequence by dependency order to avoid blocking downstream efforts",
      "fill": "none",
      "line": "none",
      "x": "2.5cm",
      "y": "5.4cm",
      "width": "28cm",
      "height": "10cm",
      "font": "Calibri",
      "size": "18",
      "bold": "false",
      "color": "2D2D2D",
      "align": "left",
      "valign": "top",
      "list": "bullet",
      "spaceBefore": "6"
    }
  }
]
```

**10-move-slide-to-pos2.json:**
```json
[
  {
    "op": "move",
    "path": "/slide[7]",
    "index": 1
  }
]
```

---
*Based on OfficeCLI v1.0.35*
