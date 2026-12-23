# Review Point Format

A review returns three things: new review points, comments on pre-existing review points, and **checks not done**. This file also has the rules to remove duplicate review points.

Each review point has two texts:

- The **Finding** is for the review report. It tells the reader what you found, with the figures, so that they can decide whether to add the point.
- The **Ask** (or the **Comment**) is the short text that is added to the binder. It tells the preparer what to do.

## Write for a person

A person reads the **Finding**, the **Ask** and the **Comment**. Write them so:

- **No ids.** Do not write a GUID, record id, account id, document id or MCP tool name in these texts. Name each thing in words: the workpaper code and name (`C15 Losses`), the cell (`F17`), the account number and name (`1100 Trade Debtors`), the document name (`Company Tax Return 2026`). Put the ids in **Sources** only.
- **Short paragraphs.** One subject in each paragraph. A maximum of three sentences in each paragraph.
- **Lists for many items.** Use a bullet list for three or more items of the same kind. For example, the gaps in a report.
- **Tables for figures.** Use a table to compare two or more figures. For example, this year and last year, or the workpaper and the return. Put each amount in its own cell, right-aligned.
- **No run-on text.** Do not join many findings into one long paragraph. If a point has many unrelated findings, make more points.

## New review point

| Field | Content |
|---|---|
| **Title** | One line. Maximum 128 characters. |
| **Binder** | The binder name and id. |
| **Stage** | The review stage that found the point. For EOY, one of: Engagement, Analytical review, Detailed workpapers, Tax return, Financial statements. For FBT, one of: Employer status and period, Classification and reconciliation, Car benefits, Other benefits and employee contributions, Reportable amounts and lodgement. For the cross-entity reviewer, Cross-entity. If you merge points from two or more stages, give each stage. |
| **Severity** | High if the point has a material impact on tax payable. Otherwise, Medium or Low only if the point is unusual. |
| **Amount** | Optional. The one amount that shows the size of the issue. For example, the tax effect or the difference. |
| **Sources** | One line for each source: a readable label, then `|`, then the ids. The label is the workpaper code and name, the cells, the account number and name, or the document name. The ids are the record id, the MCP tool call and its ids, and the `webUrl` if Active returned one. If there is no MCP call, say where you found the figure. |
| **Finding** | What is wrong and why it matters, with the key figures. Follow **Write for a person**. |
| **Ask** | What the preparer must do to clear the point. One to three sentences, with the key figure. No ids. This text is added to the binder as the review point. |

```markdown
### Div 7A loan to director has no complying agreement
- **Binder:** Jackson Pty Ltd, Accounts and Tax 2026 (id 12345)
- **Stage:** Detailed workpapers
- **Severity:** High
- **Amount:** $120,000.00
- **Sources:**
  - C30 Loans to shareholders | record 67890, webUrl https://...
  - Trial balance, 2310 Loan - Director | `active-workpapers-binders-trial-balance-get` binder 12345, account 2310
- **Finding:**

  The loan to the director increased during the year. There is no loan agreement in the binder or in the client's documents.

  | Account | 2026 | 2025 |
  |---|---:|---:|
  | 2310 Loan - Director | $120,000.00 | $85,000.00 |

  A drawing of $35,000.00 on 28 June 2026 caused the increase. If there is no complying agreement by the lodgment date, the loan is a deemed dividend.
- **Ask:** Get a complying Div 7A loan agreement for the $120,000.00 loan before the 2026 return is lodged, or treat the loan as a deemed dividend.
```

## Comment on a pre-existing review point

Use this format when there is new information about a pre-existing review point. If the review point is resolved, it is reopened.

| Field | Content |
|---|---|
| **Review point** | The id and the title of the pre-existing review point. |
| **Binder** | The binder name and id. |
| **Stage** | The review stage that found the new information. As for a new review point. |
| **Reopen** | Yes if the review point is resolved. Otherwise, no. |
| **Amount** | Optional. As for a new review point. |
| **Sources** | As for a new review point. |
| **Finding** | The new information, with the key figures. Follow **Write for a person**. |
| **Comment** | The short text to post on the review point. One to three sentences: what is still wrong and what to do. No ids. |

```markdown
### Comment: Div 7A loan to director has no complying agreement
- **Review point:** 4567, Div 7A loan to director has no complying agreement
- **Binder:** Jackson Pty Ltd, Accounts and Tax 2026 (id 12345)
- **Stage:** Detailed workpapers
- **Reopen:** Yes
- **Amount:** $120,000.00
- **Sources:**
  - Trial balance, 2310 Loan - Director | `active-workpapers-binders-trial-balance-get` binder 12345, account 2310
- **Finding:**

  The review point is resolved, but the loan increased after it was resolved. A drawing of $35,000.00 on 28 June 2026 took the balance to $120,000.00.

  The minimum yearly repayment is not made.
- **Comment:** The loan is now $120,000.00 after a $35,000.00 drawing on 28 June 2026, and the minimum yearly repayment is not made. Update the loan agreement and the minimum repayment calculation.
```

## Duplicates

Before you return review points, remove the duplicates.

Two points are duplicates only if they are on the **same binder** and about the **same underlying issue**. Points on different binders are never duplicates, even with the same subject. For example, a missing loan agreement in each of two entities is two points: each binder needs its own.

Compare each new review point with the pre-existing review points of its binder, resolved and not resolved. If a pre-existing review point is about the same issue:

- If the new review point has no new information, drop it.
- If it has new information that the pre-existing review point does not include, return a comment on the pre-existing review point. If the pre-existing review point is resolved, reopen it.

Also drop a new review point if its binder addresses it in a different way. For example, an outstanding issue or a resolved issue of that binder about the same issue.

If two or more new review points on the same binder are about the same issue, merge them into one. If two or more comments are on the same pre-existing review point, merge them into one.

## Checks not done

A check is not done when it applies to the binder but you cannot complete it. For example, the year-end bank statement is not in the binder, or there is no tax rates file. A check that does not apply to the binder is not in this list. For example, the inventory checks when there is no inventory.

Missing data is never a pass. If a check needs data that is not in the pack, and you cannot get it from Active, the check is not done. Do not decide that an item does not exist because its workpaper is missing.

Give one line for each check: the stage, the check, and the reason. Follow **Write for a person**: no ids.

```markdown
- Detailed workpapers · Bank balances agree to the year-end statements · No June 2026 statement for account 1010 Business Savings in the binder.
```

A stage is complete when each of its checks, in its instructions file and its entity file, is done or is in this list with its reason.
