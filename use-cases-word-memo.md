# Use Cases: Word — Memos

Real-world scenarios for creating and editing Word memos with OfficeCLI.

---

### Write and Revise an Internal Launch Memo

> **Persona:** Marketing Manager | **Difficulty:** Beginner | **Tags:** `word` `create` `batch` `marketing`

Go from a quick brief to a polished, ready-to-send memo without opening Word.

**Result:**

![Internal Memo - Nexora Pulse Launch](use-cases/word/files/nexora-pulse-memo.png)

**Download:** [nexora-pulse-memo.docx](use-cases/word/files/nexora-pulse-memo.docx) · [nexora-pulse-memo.py](use-cases/word/files/nexora-pulse-memo.py)

---

**User:**
> Hey, I need to put together a quick internal memo for the team about our new product launch. We're launching "Nexora Pulse" — it's our new customer analytics dashboard — on April 22nd. The memo should be addressed to the whole company, from me (Sarah Chen, Marketing Manager), and just cover the key points: what the product is, the launch date, and that there's a company-wide demo on April 18th at 2pm. Keep it short and professional, maybe like half a page. Can you create that for me?

**Agent** creates the file, then builds the memo in one batch:

<details>
<summary>Show commands (21 commands)</summary>

```bash
officecli create nexora-pulse-memo.docx

officecli batch nexora-pulse-memo.docx --input memo-batch.json
```

**memo-batch.json:**
```json
[
  {"command": "set", "path": "/", "props": {"title": "Internal Memo – Nexora Pulse Launch", "author": "Sarah Chen"}},
  {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "INTERNAL MEMO", "style": "Heading1", "align": "center"}},
  {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": ""}},
  {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "To: All Company Staff"}},
  {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "From: Sarah Chen, Marketing Manager"}},
  {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "Date: April 5, 2026"}},
  {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "Re: Nexora Pulse Product Launch"}},
  {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": ""}},
  {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "We are excited to announce the upcoming launch of Nexora Pulse, our new customer analytics dashboard designed to provide real-time insights and help our teams make data-driven decisions faster than ever."}},
  {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": ""}},
  {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "Launch Date: Nexora Pulse will officially go live on April 22nd. Mark your calendars!"}},
  {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": ""}},
  {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "Company-Wide Demo: Join us on April 18th at 2:00 PM for a live walkthrough of the platform. This is a great opportunity to see Nexora Pulse in action, ask questions, and get familiar with the features before launch. All staff are encouraged to attend."}},
  {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": ""}},
  {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "We look forward to sharing this milestone with the entire team. Please reach out to the Marketing team if you have any questions in the meantime."}},
  {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": ""}},
  {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "Best regards,"}},
  {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "Sarah Chen"}},
  {"command": "add", "parent": "/body", "type": "paragraph", "props": {"text": "Marketing Manager"}}
]
```

</details>

**User:**
> This looks great! Just one small thing — can you change the demo time to 3pm instead of 2pm? Everything else is perfect.

**Agent** finds and replaces the time across the whole document:

```bash
officecli set nexora-pulse-memo.docx / --prop find="2:00 PM" --prop replace="3:00 PM"
```

**See also:** [Add Paragraphs](word-paragraph-add) · [Batch Commands](command-batch) · [Find & Replace](command-set-word) · [Create a Document](command-create)

---
*Based on OfficeCLI v1.0.34*
