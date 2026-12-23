# FBT workbook

Notes on the FBT workbook of a binder: its sheets, how to extract it, and how to read it. The binder gatherer, the FBT review and each check stage use them.

## Sheets

- **FB18**, the return. Its tab name varies by pack — "FB18 FBT Return Overview" on current binders — so find it by the `FB18` prefix rather than the full name. It carries **Items 14 to 20 and Item 23**, not every item on the ATO return. Employer FBT status is cell **F11**: `No` for a taxable employer, or `Yes - Rebatable`, or `Yes - Exempt`.
- **FB19**, the employee summary. It carries each employee's state, grossed-up amount and reportable amount by benefit. Find it by the `FB19` prefix, as for FB18.
- **Sheet_Named_Ranges**, the named-range store. FB18 reads from this store with SUMIF, so the return's **figures** reconcile from the store alone. Its text and dates do not: column C is `=IFERROR(SUM(…),0)`, so every range holding a word or a date reads **0**, `FB10_MVMakeModel` among them. A car's make and model — the field the electric-car check turns on — is invisible to a store-only reader. Read text off the tab that owns it, never off the store. Column **A** of the store names that owning tab for each range, and is the only reliable map between a range and its sheet. **The store is hidden and has no worksheet id**, so `active-workpapers-worksheets-list` will not show it and you cannot request it by id. Reach it by name, with the `sheetNames` parameter on `active-workpapers-worksheets-link`.
- **HNSW_Summary** — a second hidden store, also absent from `worksheets-list` and also reachable only by name. FB19 reads from it through `INDIRECT`, so without it every employee's state, grossed-up amount and per-benefit reportable column on FB19 reads nil. It is itself formula-driven, so it populates only when the sheets it reads are in the same extract as it is.
- Each **EMPS `<name>`** worksheet, one per employee, and each benefit worksheet.
- The **rates worksheets**, for example TR_1 and TR_2. The benefit sheets take their rates from them, so they must be in the extract. Do not read or check them. The firm maintains them centrally, and the review uses the rates files in `tax-rates/`.

## Extracts

An extract is one call to `active-workpapers-worksheets-link`. It holds **only** the sheets you name, and Active recalculates it with only those sheets. A sheet left out does not merely go missing: every cell that reaches it, directly or through `INDIRECT`, reads nil in that extract, and a nil looks like a finding.

The tool has three limits:

- **25 sheets in each call.** Ids in `worksheetIds` and names in `sheetNames` count together.
- **All or nothing.** If one named sheet is unknown, deleted or not in the workbook, the tool extracts nothing.
- **50 MB in each extract.**

**Which sheets.** Take each worksheet that `active-workpapers-worksheets-list` returns with `isInitialised` true. A worksheet with `isInitialised` false is not in the workbook yet: do not name it, add it to the **Not gathered** list, and put each check that needs it in the **checks not done**. Also name `Sheet_Named_Ranges` and `HNSW_Summary` by `sheetNames`. If the tool rejects the call because one of these two is not in the workbook, call again once without it, and add it to the **Not gathered** list. Take every initialised worksheet rather than only the ones the store refers to: you cannot read the store until you have the extract, and a benefit worksheet left out reads as a nil benefit.

**One extract when the sheets fit.** If all the sheets are 25 or fewer, take them in one extract, `FBT workbook.xlsx`.

**Batches when they do not fit.** The **shared sheets** are FB18, FB19, `Sheet_Named_Ranges`, `HNSW_Summary` and the rates worksheets. Put the shared sheets in every extract. Fill the first extract with the benefit worksheets, then fill the next extracts with the EMPS worksheets, up to 25 sheets in each. Name them `FBT workbook 1.xlsx`, `FBT workbook 2.xlsx`, and so on. If an extract is more than 50 MB, use smaller batches. Do not merge the extracts into one file: each one is correct only for the sheets it holds.

**The extract manifest.** Write `worksheets/extracts.md`: one line for each extract, with its file name, the names of all its sheets, and the sheets in its `MISSING-SHEETS:` message, if any.

**Missing sheets after the download.** With one extract, a `MISSING-SHEETS:` message names a sheet that this file does not list. Do **Fill the missing sheets** in `../binder-gatherer.md`. With batches, each extract misses the sheets of the other batches by design. Do not fill them: record them in the manifest only.

**Read each figure from an extract that holds every sheet its formula reaches.** A total on FB18 is right only in an extract that holds every benefit worksheet. An employee's row on FB19 is right only in an extract that holds that employee's EMPS worksheet. If no extract holds all the sheets a figure needs, put the check in the **checks not done**, with the reason that the workbook is too large for one extract.

**A missing sheet.** If you find later that a figure needs a sheet that is not in its extract, take one new extract that names every sheet of that extract plus the missing one, within the 25-sheet limit. Add it to the manifest and read the figure again from the new copy. Do not extract the missing sheet on its own.

The signed URL expires in about 15 minutes, so fetch it immediately, and URL-encode the spaces in the sheet names.

## Range names

Benefit codes, used in the store and in Item 23: FBT2 board, FBT3 car parking, FBT4 debt waiver, FBT5 meal entertainment, FBT6 housing, FBT7 housing loan, FBT8 LAFHA, FBT9 loan, FBT10 car (single), FBT11 residual motor vehicle, FBT12 property external, FBT13 property in-house, FBT14 residual, FBT15 expense payment, FBT20 car (multi). Most register `FBTnn_GrossTaxValue`, `_EmpCont`, `_Reduction` and `_TaxableVal`, plus `_TotalType1` or `_TotalType2` for the amount grossed up; cars also carry `_SFM*` for the statutory formula and `_OCM*` for operating cost. **FBT10 does not follow the convention**, and nor will others — read the store and work from the names it actually holds rather than assuming the pattern. **FBT3** is shaped `FBT3_GrossTaxValue`, `_EmpContType1`, `_EmpContType2`, `_TotalEmpCont`, which FB18's Item 23N formula will confirm; on a binder with no car parking there is no FB03 tab and no FBT3 entry at all, so absence there is not a defect.

Watch the two families apart: a tab's **input** ranges are `FBnn_` and its **outputs** are `FBTnn_` — `FB10_MVMakeModel` against `FBT10_TaxableVal`, one character apart on the same tab. It is not a consistent transformation either: FB09's outputs are `FBT9_*`. Use column A of the store rather than deriving a name.

## Reading the workbook

Read every sheet from the one downloaded copy, in a single script. Print the figures only. Never read the workbook itself into the conversation.

Three things about the workbook. The pack uses the Excel `_xlfn.SINGLE()` operator in many summary cells; it is a passthrough for these scalar named ranges, so treat `SINGLE(x)` as `(x)` if a recalculation outside Excel shows `#NAME?`. And meal entertainment under the 50/50 method is an entity-level benefit: it is in the return and the store but on no employee sheet, so expect it to be the reconciling item between the employee sheets and the return. And a nil in a sheet you extracted may belong to the extract rather than to the binder — step 7 of `fbt-review.md` says how to tell.
