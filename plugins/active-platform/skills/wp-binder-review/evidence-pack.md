# Evidence Pack

The **evidence pack** is the data of one binder, in files. The binder gatherer writes it. The binder reviewer and the cross-entity reviewer read it.

The pack is a folder in the run folder, named with the binder name and the binder id. Two entities can have binders with the same name. Use the field names that Active returns as the column names in each `.csv` file.

| File | Job types | Content |
|---|---|---|
| `binder.md` | All | Binder name, id and `webUrl`. Client name and id, and the client group if there is one. Job type. Entity type. Financial year and period dates. Each role-holder that Active returns. The **Not gathered** list. **Not reviewable** and the reason, if the binder has nothing to review. |
| `trial-balance.csv` | All | One row for each leaf account: account id, number, name, classification, one column for each balance column (for example the current year and the prior year), `RecordCount`, `UnreconciledCount`. |
| `workpapers.csv` | All | One row for each workpaper record: record id, code, name, record type, status, reconciliation state, `ReconciliationAmount`, linked account number, section, flag, number of attached documents. |
| `issues.md` | All | Each matter on the binder: id, kind, title, status (outstanding or resolved), assignee, the newest message, `webUrl`. |
| `documents.md` | All | Each document of the client, or of its client group, for the year of the binder and the prior year, and each older document found with no year filter: number, title, type, year, client, id, `webUrl`, the path of its text file if it is in `documents/`, and each `NOTE:` from `scripts/to-text.py`. |
| `cross-entity.md` | EOY, in a cross-entity review only. | Each trial balance account, workpaper line and worksheet line that names another entity in the client group, or is a loan, a distribution or another related-party item. For each: the account or the cell, the balances, and the reference: the MCP tool and the ids, or the file and the cell. |
| `records.md` | EOY | One `##` heading for each workpaper record, with its code and name. Under it: the status, the linked account, the reconciliation figures, the notes in full as text, and each attached document with its name, id and `webUrl`. |
| `worksheets/` | EOY, FBT | One `.md` file for each tab of each downloaded worksheet, from `scripts/to-text.py`. For FBT, the workbook extracts, `FBT workbook.xlsx` or `FBT workbook 1.xlsx` and on, and their tabs. `extracts.md` lists the sheets of each downloaded file, the sheets its formulas reach that it does not hold, and its `NOTE:` messages, for example `#REF!` cells. Each line is one row: each cell that is not empty, as its reference and its value, and its number format if it is not General. A formula cell with no saved value shows its formula and `[not calculated]`. The downloaded files stay in the folder. |
| `documents/` | EOY, FBT | One `.txt` file for each downloaded document, from `scripts/to-text.py`, named with the full file name, for example `Engagement letter.pdf.txt`. A Word file has its headers and footers first, then its body in document order. The first-page and even-page headers and footers are included if the document uses them. Tracked insertions are in the text and tracked deletions are not. Text that was moved with tracking is only at its new place. The downloaded files stay in the folder. |

## Not gathered

When the gatherer cannot get an item that its instructions name, it adds the item and the reason to the **Not gathered** list in `binder.md`. For example: "Tax return: no current-year tax return in the client's documents." An item that says **not searched** is not evidence that a document is missing.

## Machine extracts

`scripts/to-text.py` writes the files in `worksheets/` and `documents/`. They are faithful machine extracts: a model did not copy them. But they show only the text of the file. An image, a scanned page or a chart is not in them. A model writes all the other files, and they can have copy errors.
