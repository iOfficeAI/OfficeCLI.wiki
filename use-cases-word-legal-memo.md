### Draft a Professional Legal Contract Review Memo

> **Persona:** Legal Coordinator | **Difficulty:** Intermediate | **Tags:** `word` `create` `legal`

Generate a polished attorney memo with firm branding, structured legal analysis, and recommended actions — from a single conversation.

**Download:** [legal-contract-review-memo.docx](use-cases/word/files/legal-contract-review-memo.docx) · [legal-contract-review-memo.py](use-cases/word/files/legal-contract-review-memo.py)

![Draft a Professional Legal Contract Review Memo](use-cases/word/files/legal-contract-review-memo.png)

**See also:** [Add Paragraphs](word-paragraph-add) · [Paragraph Styles](word-style-add) · [Batch Commands](command-batch) · [Create a Document](command-create) · [Header & Footer](word-header-footer-add)

---

**User:**
> Hey, I need help putting together a legal contract review memo in Word — something that looks really polished and professional, like something a senior attorney would send to a client.
> 
> **Purpose:** Summary memo from a law firm partner to a client, reviewing a vendor software agreement before they sign it.
> 
> **Sections:**
> 1. Header block (law firm name: "Hargrove & Winslett LLP", attorney name: "Patricia Malone, Partner", client name: "Drayfield Technologies", date: today)
> 2. Executive Summary (2-3 sentences saying the agreement has three material issues requiring attention before execution)
> 3. Key Issues Identified (numbered list, three issues):
>    - Limitation of Liability clause caps damages at 3 months of fees — inadequate for a mission-critical SaaS product
>    - IP Ownership clause is ambiguous on derivative works created using client data
>    - Auto-renewal clause has a 90-day notice window with no grace period — highly unfavorable
> 4. Recommended Actions (bullet list per issue)
> 5. Conclusion (urging client not to sign until revisions are made)
> 
> Styling: formal law firm look — classic serif font, subtle use of dark navy for headings, thin horizontal rule after the header, the firm name in large bold text at the top. Should feel like a real attorney memo.

**Agent** creates the document with firm branding, structured sections, and professional styling:

<details>
<summary>Show commands (65 commands)</summary>

```bash
officecli create legal-contract-review-memo.docx
```

**legal-memo-batch.json:**
```json
[
  {
    "command": "set",
    "path": "/",
    "props": {
      "title": "Contract Review Memo \u2013 Vendor Software Agreement",
      "author": "Patricia Malone",
      "defaultFont": "Georgia",
      "marginTop": "1440",
      "marginBottom": "1440",
      "marginLeft": "1440",
      "marginRight": "1296"
    }
  },
  {
    "command": "add",
    "parent": "/styles",
    "type": "style",
    "props": {
      "id": "FirmName",
      "name": "FirmName",
      "type": "paragraph",
      "font": "Georgia",
      "size": "28",
      "bold": "true",
      "color": "1B2A4A",
      "alignment": "center",
      "spaceAfter": "0",
      "spaceBefore": "0"
    }
  },
  {
    "command": "add",
    "parent": "/styles",
    "type": "style",
    "props": {
      "id": "MemoHeading",
      "name": "MemoHeading",
      "type": "paragraph",
      "font": "Georgia",
      "size": "13",
      "bold": "true",
      "color": "1B2A4A",
      "spaceBefore": "200",
      "spaceAfter": "80"
    }
  },
  {
    "command": "add",
    "parent": "/styles",
    "type": "style",
    "props": {
      "id": "MemoBody",
      "name": "MemoBody",
      "type": "paragraph",
      "font": "Georgia",
      "size": "11",
      "color": "1A1A1A",
      "spaceBefore": "0",
      "spaceAfter": "120"
    }
  },
  {
    "command": "add",
    "parent": "/styles",
    "type": "style",
    "props": {
      "id": "MemoHeaderField",
      "name": "MemoHeaderField",
      "type": "paragraph",
      "font": "Georgia",
      "size": "11",
      "color": "222222",
      "spaceBefore": "0",
      "spaceAfter": "40"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "text": "HARGROVE & WINSLETT LLP",
      "style": "FirmName"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "text": "Attorneys at Law",
      "font": "Georgia",
      "size": "11",
      "italic": "true",
      "color": "4A5568",
      "alignment": "center",
      "spaceAfter": "80",
      "spaceBefore": "0"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "text": "",
      "font": "Georgia",
      "size": "4",
      "spaceAfter": "0",
      "spaceBefore": "0",
      "pbdr.bottom": "single;6;1B2A4A;1"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "text": "",
      "font": "Georgia",
      "size": "4",
      "spaceAfter": "60",
      "spaceBefore": "0"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoHeaderField"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoHeaderField"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoHeaderField"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoHeaderField"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "text": "",
      "font": "Georgia",
      "size": "4",
      "spaceAfter": "0",
      "spaceBefore": "100",
      "pbdr.bottom": "single;2;B0B8C8;1"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "text": "",
      "font": "Georgia",
      "size": "6",
      "spaceAfter": "120",
      "spaceBefore": "0"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoHeading",
      "text": "I. EXECUTIVE SUMMARY"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "We have completed our review of the proposed Vendor Software Agreement (the \"Agreement\") submitted for execution by Drayfield Technologies. Our review has identified three material issues that present significant legal and commercial risk to your organization and that must be addressed prior to execution.",
      "lineSpacing": "276"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "We strongly advise against executing the Agreement in its current form. The concerns identified herein are not minor drafting preferences; they represent substantive provisions that could expose Drayfield Technologies to material financial liability and intellectual property risk. Negotiation of revised terms is warranted before proceeding.",
      "lineSpacing": "276"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "text": "",
      "font": "Georgia",
      "size": "4",
      "spaceAfter": "0",
      "spaceBefore": "60",
      "pbdr.bottom": "single;2;B0B8C8;1"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "text": "",
      "font": "Georgia",
      "size": "6",
      "spaceAfter": "80",
      "spaceBefore": "0"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoHeading",
      "text": "II. KEY ISSUES IDENTIFIED"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoHeading",
      "text": "Issue 1 \u2014 Limitation of Liability",
      "bold": "true",
      "size": "11",
      "color": "2C3E6B",
      "spaceBefore": "120",
      "spaceAfter": "60"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "The Agreement's Limitation of Liability clause caps the vendor's aggregate damages exposure at three (3) months of fees paid by the client. For a mission-critical SaaS product on which Drayfield Technologies' core operations depend, this ceiling is wholly inadequate. In the event of a material service failure, data breach, or prolonged outage, the recoverable damages would bear no reasonable relationship to the actual losses suffered.",
      "lineSpacing": "276"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "Market-standard provisions for mission-critical SaaS arrangements typically provide a liability cap of twelve (12) months of fees, with carve-outs for gross negligence, willful misconduct, and breaches of confidentiality.",
      "lineSpacing": "276"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoHeading",
      "text": "Issue 2 \u2014 Intellectual Property Ownership",
      "bold": "true",
      "size": "11",
      "color": "2C3E6B",
      "spaceBefore": "120",
      "spaceAfter": "60"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "The IP Ownership clause fails to adequately address the ownership of derivative works, models, or outputs that are generated through processing of client data. As currently drafted, the clause is ambiguous as to whether the vendor may claim rights in derivative intellectual property arising from analysis of, or learning from, Drayfield Technologies' proprietary data.",
      "lineSpacing": "276"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "This ambiguity presents a significant risk that the vendor could assert ownership interests in outputs or improvements derived from your confidential information. The clause requires revision to expressly vest all such derivative works in Drayfield Technologies.",
      "lineSpacing": "276"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoHeading",
      "text": "Issue 3 \u2014 Auto-Renewal and Notice Window",
      "bold": "true",
      "size": "11",
      "color": "2C3E6B",
      "spaceBefore": "120",
      "spaceAfter": "60"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "The auto-renewal provision requires ninety (90) days' written notice of non-renewal prior to the end of each contract term. The clause contains no grace period, no constructive notice exception, and no obligation on the vendor's part to provide advance reminder notice. This structure is highly unfavorable and creates a substantial risk of inadvertent multi-year renewals at potentially unfavorable rates.",
      "lineSpacing": "276"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "Industry practice for commercial SaaS agreements typically calls for notice periods of thirty (30) to sixty (60) days, with a reasonable cure window and a vendor obligation to provide timely renewal reminder notices.",
      "lineSpacing": "276"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "text": "",
      "font": "Georgia",
      "size": "4",
      "spaceAfter": "0",
      "spaceBefore": "60",
      "pbdr.bottom": "single;2;B0B8C8;1"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "text": "",
      "font": "Georgia",
      "size": "6",
      "spaceAfter": "80",
      "spaceBefore": "0"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoHeading",
      "text": "III. RECOMMENDED ACTIONS"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "With respect to the Limitation of Liability clause:",
      "bold": "true",
      "spaceAfter": "40"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "Negotiate an increase in the aggregate liability cap to no less than twelve (12) months of fees paid.",
      "listStyle": "bullet",
      "font": "Georgia",
      "size": "11",
      "spaceAfter": "60",
      "leftIndent": "360"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "Insist on express carve-outs from the cap for breaches of confidentiality, data security incidents, gross negligence, and willful misconduct.",
      "listStyle": "bullet",
      "font": "Georgia",
      "size": "11",
      "spaceAfter": "60",
      "leftIndent": "360"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "Request inclusion of a mutual limitation clause ensuring parity of exposure between both parties.",
      "listStyle": "bullet",
      "font": "Georgia",
      "size": "11",
      "spaceAfter": "120",
      "leftIndent": "360"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "With respect to the Intellectual Property Ownership clause:",
      "bold": "true",
      "spaceAfter": "40"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "Demand insertion of an explicit provision confirming that all derivative works, trained models, or outputs generated from client data remain the exclusive property of Drayfield Technologies.",
      "listStyle": "bullet",
      "font": "Georgia",
      "size": "11",
      "spaceAfter": "60",
      "leftIndent": "360"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "Require the vendor to provide an express covenant not to use client data for model training, product improvement, or any purpose beyond contracted service delivery.",
      "listStyle": "bullet",
      "font": "Georgia",
      "size": "11",
      "spaceAfter": "60",
      "leftIndent": "360"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "Ensure alignment with Drayfield Technologies' existing IP policies and any applicable data processing obligations.",
      "listStyle": "bullet",
      "font": "Georgia",
      "size": "11",
      "spaceAfter": "120",
      "leftIndent": "360"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "With respect to the Auto-Renewal clause:",
      "bold": "true",
      "spaceAfter": "40"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "Negotiate the non-renewal notice period down to thirty (30) days, or at most sixty (60) days.",
      "listStyle": "bullet",
      "font": "Georgia",
      "size": "11",
      "spaceAfter": "60",
      "leftIndent": "360"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "Require the vendor to provide written reminder notice no less than sixty (60) days prior to the non-renewal deadline as a condition precedent to auto-renewal.",
      "listStyle": "bullet",
      "font": "Georgia",
      "size": "11",
      "spaceAfter": "60",
      "leftIndent": "360"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "Negotiate a thirty (30) day grace period following inadvertent renewal with no fee obligation for the grace period term.",
      "listStyle": "bullet",
      "font": "Georgia",
      "size": "11",
      "spaceAfter": "120",
      "leftIndent": "360"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "text": "",
      "font": "Georgia",
      "size": "4",
      "spaceAfter": "0",
      "spaceBefore": "60",
      "pbdr.bottom": "single;2;B0B8C8;1"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "text": "",
      "font": "Georgia",
      "size": "6",
      "spaceAfter": "80",
      "spaceBefore": "0"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoHeading",
      "text": "IV. CONCLUSION"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "Based on our review, we advise Drayfield Technologies not to execute the Agreement in its current form. The three issues identified above represent substantive deficiencies in the contract terms that could expose the company to disproportionate financial liability, unintended loss of intellectual property rights, and unwanted automatic multi-year renewals.",
      "lineSpacing": "276"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "We recommend that Drayfield Technologies request a revised draft from the vendor incorporating the negotiated changes outlined herein. We are available to assist with drafting proposed redlines and to conduct further negotiations on your behalf as needed. Please do not hesitate to contact this office at your earliest convenience.",
      "lineSpacing": "276"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "text": "",
      "font": "Georgia",
      "size": "6",
      "spaceAfter": "40",
      "spaceBefore": "160"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "Respectfully submitted,",
      "spaceAfter": "40"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "text": "",
      "font": "Georgia",
      "size": "6",
      "spaceAfter": "40"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "Patricia Malone",
      "bold": "true",
      "spaceAfter": "0"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "Partner, Hargrove & Winslett LLP",
      "spaceAfter": "0"
    }
  },
  {
    "command": "add",
    "parent": "/body",
    "type": "paragraph",
    "props": {
      "style": "MemoBody",
      "text": "pmalone@hargrove-winslett.com",
      "italic": "true",
      "spaceAfter": "0"
    }
  }
]
```

**legal-memo-header-fields.json:**
```json
[
  {
    "command": "add",
    "parent": "/body/p[5]",
    "type": "run",
    "props": {
      "text": "TO: ",
      "font": "Georgia",
      "size": "11",
      "bold": "true",
      "color": "1B2A4A"
    }
  },
  {
    "command": "add",
    "parent": "/body/p[5]",
    "type": "run",
    "props": {
      "text": "Drayfield Technologies",
      "font": "Georgia",
      "size": "11",
      "bold": "false",
      "color": "1A1A1A"
    }
  },
  {
    "command": "add",
    "parent": "/body/p[6]",
    "type": "run",
    "props": {
      "text": "FROM: ",
      "font": "Georgia",
      "size": "11",
      "bold": "true",
      "color": "1B2A4A"
    }
  },
  {
    "command": "add",
    "parent": "/body/p[6]",
    "type": "run",
    "props": {
      "text": "Patricia Malone, Partner",
      "font": "Georgia",
      "size": "11",
      "bold": "false",
      "color": "1A1A1A"
    }
  },
  {
    "command": "add",
    "parent": "/body/p[7]",
    "type": "run",
    "props": {
      "text": "DATE: ",
      "font": "Georgia",
      "size": "11",
      "bold": "true",
      "color": "1B2A4A"
    }
  },
  {
    "command": "add",
    "parent": "/body/p[7]",
    "type": "run",
    "props": {
      "text": "April 5, 2026",
      "font": "Georgia",
      "size": "11",
      "bold": "false",
      "color": "1A1A1A"
    }
  },
  {
    "command": "add",
    "parent": "/body/p[8]",
    "type": "run",
    "props": {
      "text": "RE: ",
      "font": "Georgia",
      "size": "11",
      "bold": "true",
      "color": "1B2A4A"
    }
  },
  {
    "command": "add",
    "parent": "/body/p[8]",
    "type": "run",
    "props": {
      "text": "Review of Vendor Software Agreement \u2014 Pre-Execution Analysis",
      "font": "Georgia",
      "size": "11",
      "bold": "false",
      "color": "1A1A1A"
    }
  }
]
```

</details>

---
*Based on OfficeCLI v1.0.35*
