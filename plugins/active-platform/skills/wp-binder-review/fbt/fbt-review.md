# FBT review

Each file path in this file is relative to the folder of this file.

Review one FBT (Fringe Benefits Tax) binder. The FBT year runs 1 April to 31 March. "FY2026" means the year that ends 31 March 2026.

## Process

Step 1 gets the info that the check stages need. Steps 2 to 6 are the check stages. Step 7 verifies the passes.

**Work through the stages yourself, in order, in this context.** A sub-agent per stage was tried and measured: on a two-employee binder it came to 63 turns against 61 for the inline run, so it bought nothing.

Hand a stage to a sub-agent only where one stage's own reading would crowd out the rest of the review, and record in the **summary info** that you did, with the employee-sheet count, so the next run can be compared against this one.

For each check stage you do give a sub-agent, give it:

- the binder name and id
- the info from step 1 in the **Give** line of the stage
- the entity type of the binder
- the full path of the **Instructions** file of the stage
- the full path of the review point format, `../review-point-format.md`
- the full path of `workbook.md`, of this file for step 7 on passes, and of `../binder-reviewer.md` for **A nil can be an extract artifact**

A worksheet in a **Give** line means the full path of `worksheets/extracts.md` and of each workbook extract in the evidence pack, and the sheet's name, plus the figures you have already printed from it. The sub-agent reads every sheet from those local copies. **It does not take its own extract**, for the reasons **Extracts** in `workbook.md` gives. If it finds a formula that reaches a sheet outside its extract, it names that sheet in what it returns, and you take a new extract, as **A missing sheet** in `workbook.md` says, and run that stage again. It can use the MCP tools for anything outside the workbook, such as documents, the ledger and matters.

Each stage, whether a sub-agent runs it or you do, returns:

- its review points, in the format in `../review-point-format.md`. The **Stage** is the heading of the stage in this file, for example `Car benefits`.
- the **checks passed**, each with the cell or figure it rests on, so that step 7 can check them again
- the **checks not done**, in the format in `../review-point-format.md`. For example, no ledger to test the completeness of the cars against, or no activity statements to agree the instalments with.

Every check a stage ran ends in one of three places: a review point, the checks passed, or the checks not done. A check in none of them was never run.

### 1. Prepare

Read `workbook.md`. It describes the sheets of the workbook and how to read them.

The evidence pack has the FBT workbook in `worksheets/`: one extract, `FBT workbook.xlsx`, or a batch of extracts, `FBT workbook 1.xlsx` and on, with one `.md` file for each of their sheets. `worksheets/extracts.md` lists the sheets in each extract. It also has the activity statements and the lodgement evidence in `documents/`. Check the **Not gathered** list in `binder.md`:

- If the workbook is in the list and there is no extract, take the extracts yourself, as **Extracts** in `workbook.md` says, into the `worksheets/` folder of the pack.
- If a worksheet is in the list because it is not initialised, put each check that needs it in the **checks not done**.
- If the activity statements are in the list, stage 6 reports the Item 20 instalments as unagreed rather than passing them. There is no tool that returns instalments directly.
- If the lodgement evidence is in the list, stage 6 has no evidence to tell a lodged return from a late one.

Get the full path of the FBT rates file for the FBT year of the binder, `tax-rates/FY<year>.md`. For example, use `tax-rates/FY2026.md` for the year that ends 31 March 2026. If there is no file for the year, give no rates file to the check stages, and add the rates to the **checks not done**. If the file has no row for a rate that a check needs, put that check in the **checks not done**. Do not use the rate of another year.

Each stage below ends by telling you to follow `<stage>.<entity type>.md` if it exists. **For FBT, none of those files ship yet** — the branch that matters here is the employer's FBT status on FB18, not the entity type, and a company can be a rebatable employer. Take the status from F11 and do not look for an entity-type file unless one appears.

### 2. Employer status and period

**Give:** FB18 and the employee sheets.

**Instructions:** `employer-and-period.md`

### 3. Classification and reconciliation

**Give:** FB18, the named-range store, the employee sheets, and the rates file.

**Instructions:** `classification-and-reconciliation.md`

### 4. Car benefits

**Give:** the car worksheets, the employee sheets, the named-range store, and the rates file.

**Instructions:** `car-benefits.md`

### 5. Other benefits and employee contributions

**Give:** the benefit worksheets, the employee sheets, the named-range store, and the rates file.

**Instructions:** `other-benefits.md`

### 6. Reportable amounts and lodgement

**Give:** FB18, FB19, `HNSW_Summary`, the employee sheets, the activity statements, the lodgement evidence, and the rates file.

**Instructions:** `rfba-and-lodgement.md`

### 7. Verify the passes

Check each of the **checks passed** from steps 2 to 6 against its source, as for a finding. A check recorded as passed says the workpaper is right on that point, and nobody looks at it again — so a wrong pass is more dangerous than a missed finding, not less. If a stage recorded no checks passed, build its list before this step rather than skipping it: a stage you cannot audit has not been reviewed.

For each check you are about to record as passed, confirm the value it rests on is one you **read**, not one you worked out. Where a cell holds something that does not resolve — a code, a model name or a description that is not quite any real one, a date or amount that does not parse — do not normalise it to the nearest thing that makes sense. Record what the cell actually says, and raise it as a review point.

A value you had to interpret to make sense of is a finding, not a pass. If you find yourself writing a conclusion that is more specific or more confident than the cell it came from, that is the signal.

**A nil you read can be an artifact of how you read it.** `active-workpapers-worksheets-link` returns only the sheets you asked for. A formula that reaches a sheet outside that set reads as nil in the extract whatever the binder actually holds — Active's packs use `INDIRECT` to reach hidden summary sheets, so this is common, not rare.

So apply **A nil can be an extract artifact** in `../binder-reviewer.md` to each nil, blank, zero or `#REF!` that a finding or a pass rests on. For a new extract, follow **A missing sheet** in `workbook.md`.

The checks passed stay in this review. Do not put them in the **summary info** or the report.
