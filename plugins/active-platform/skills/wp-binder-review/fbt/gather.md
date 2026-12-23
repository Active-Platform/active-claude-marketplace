# FBT gather

Gather the FBT data for the evidence pack. The FBT year runs 1 April to 31 March. "FY2026" means the year that ends 31 March 2026.

## 1. Workbook

Read `workbook.md` first, in the same folder as this file. Its **Extracts** section is strict: a sheet left out of an extract makes other sheets read nil.

1. Call `active-workpapers-worksheets-list` with the binder id. Get all pages.
2. Choose the sheets and the extracts, as **Extracts** in `workbook.md` says.
3. For each extract, call `active-workpapers-worksheets-link`, and download the file at once, as step 2 of **Download a file** in `../binder-gatherer.md` says. Save it to `worksheets/` with the name in **Extracts**. Then convert it, as in steps 3 and 4 of **Download a file**. For a `MISSING-SHEETS:` message, follow **Missing sheets after the download** in `workbook.md`.
4. Write `worksheets/extracts.md`.

If the tool rejects an extract for a reason that **Extracts** does not cover, add the workbook to the **Not gathered** list with the error, and go to section 2.

Do not download a worksheet on its own.

## 2. Documents

Download and convert these documents, with **Download a file** in `../binder-gatherer.md`. Look first in `documents.md`, then search, as step 5 of `../binder-gatherer.md` says.

- Each lodged activity statement for the FBT year.
- Evidence that the FBT return for the year was lodged: a lodgement confirmation, an ATO notice of assessment, or a lodgement history.

If there are none, add them to the **Not gathered** list.
