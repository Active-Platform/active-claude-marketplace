# Report Preparation Guide

Prepare the review report as one HTML page in the Active house style. Start from `report-template.html`. Do not write the page from the start.

## Steps

1. Copy `report-template.html`.
2. Replace each `{{...}}` placeholder with real values. The text in a placeholder tells you what to put there.
3. For each `REPEAT` block, make one copy for each item. Then remove the `REPEAT` and `END REPEAT` comments.
4. Remove the parts that do not apply. The comments in the template tell you when. Then remove all the other HTML comments.
5. Make sure that no `{{` remains in the page.
6. Save the page as a `.html` file in the run folder. Name it with the client group and the date, for example `Jackson Binder Review 2026-11-27.html`. You need this file to file the report in the binders. The skill deletes the run folder at the end, so if you cannot publish the page as an artifact in step 7, this file is the only copy of the review and step 7 of `../SKILL.md` asks the user before deleting it.
7. Publish the page as an HTML artifact. Use a title of two to four words, for example `Jackson Binder Review`. If you cannot publish an artifact, give the user the path of the `.html` file.
8. In the chat, give the link to the report and the number of proposed review points.

## Tabs

The report has one tab for each binder, then one **Cross-entity** tab. The tabs use CSS only.

- For each tab, add one `<input>`, one `<label>` and one `<section>`. Keep the three lists in the same order. The `for` of each label is the `id` of its input.
- Only the first input has `checked`.
- The count on each tab is the number of proposed review points in that tab.
- The CSS supports a maximum of 12 tabs: 11 binder tabs and the Cross-entity tab.
- The Cross-entity tab and the cross-entity block in the footer are only for a cross-entity review.

## What goes where

| Report part | Content |
|---|---|
| Header | The client group, the year, and the date and time you made the report, in Australian local time. Say if this is a preparer review or a manager review. |
| Summary | The number of proposed review points, new and comments, the number of binders, and the number of outstanding items. |
| Binder tab, head | The binder name, the job type, the entity type, and each role-holder that Active returns. For example, partner, manager, reviewer and preparer. The binder id goes in `data-binder-id`. |
| Binder tab, section 1, new review point | Top line: the number, the severity pill (only if the point has a severity), the **Stage**, the workpaper codes and names from the **Sources**, and the **Amount** (only if there is one). Then the **Title**, the **Finding**, the source chips, and the **Ask** in the **Proposed review point** box. Show the legend above the tabs only if a point has a severity. |
| Binder tab, section 1, comment | Top line: the number, the `COMMENT` pill, the `REOPENS` pill (only if **Reopen** is yes), the **Stage**, the workpaper codes and the **Amount**. Then the title of the pre-existing review point, the **Finding**, the source chips, and the **Comment** in the **Proposed comment** box, with the status line. The review point id goes in `data-review-point-id`. |
| Binder tab, not reviewable | If the **summary info** says **Not reviewable**, put the reason at the top of section 1, for example "Not reviewed: the binder has no trial balance." Do not show an empty review as a clean one. |
| Binder tab, section 2 | Each outstanding issue from the **summary info** of the binder on one line, with its kind and title. Incomplete workpapers on one line, as the code and name of each. |
| Cross-entity tab | The review points from the cross-entity reviewer. Show the name of the binder that each point is added to. |
| Footer | The **checks not done** from the **summary info** of each binder and from the cross-entity reviewer, as one list for each binder. |

## Finding to HTML

The **Finding** is Markdown. Convert it to HTML in `<div class="c-body">`:

- Each paragraph is one `<p>`. Do not join paragraphs.
- A bullet list is a `<ul>`.
- A table is a `<table>` in `<div class="tbl">`. The first row is `<th>` cells. Give each amount cell, and its heading, `class="n"`. Give a difference cell that is not nil `class="n diff"`.
- Put key figures in text in `<span class="fig">`. Do not use `fig` in table cells.

If a **Finding** is one long paragraph with many figures, split it. Put the figures that compare in a table, and the items of the same kind in a list. Do not change the facts.

## Source chips

Each line in **Sources** is a readable label, then `|`, then the ids. The chip text is the label only. Put the ids and the MCP tool name in `data-ids`. If the ids include a `webUrl`, make the chip a link to it.

## Rules

- **No ids on show.** Do not show a GUID, a record id, a document id or an MCP tool name in the visible text of the report. This includes the notes above each section. Name each thing in words: the workpaper code and name, the cell, the account number and name, the document name. Ids go only in `href` and `data-*` attributes. If a text from a reviewer has an id in it, replace the id with the name of the thing, or remove it.
- **Order.** In each binder tab, put the proposed review points in the order of their stages. For EOY: Engagement, Analytical review, Detailed workpapers, Tax return, Financial statements. For FBT: Employer status and period, Classification and reconciliation, Car benefits, Other benefits and employee contributions, Reportable amounts and lodgement. In a stage, put new review points before comments.
- **Numbers.** Number the proposed review points 1, 2, 3, with no gaps, across all tabs in tab order. Use the same numbers in the chat. Do not number the outstanding items.
- **Keep the sections apart.** In each binder tab, section 1 comes first, then section 2. Section 1 holds only proposed review points. Section 2 holds only outstanding items.
- **Do not change the style.** Do not change the CSS tokens, the fonts or the layout. The tokens are the Active house style, with light and dark modes.
- **Amounts.** Use the accounting format: a comma for each thousand, negatives in parentheses, zero as a dash, for example `$85,000.00`, `($1,200.00)`, `-`. Put key figures in `<span class="fig">`.
- **Dates.** Write dates in full, for example `30 June 2026`.
- **Special characters.** Write them as HTML entities, for example `&amp;`, `&middot;`, `&rsaquo;`. Escape `<` and `>` in text from Active.
- **Links.** Make a source chip a link only if Active returned a `webUrl` for it. Use only `https` links. Do not make up a link or an id.
- **Data.** Show only what the MCP tools returned.
- **No buttons or scripts.** The user chooses the points in the chat, not in the report.
