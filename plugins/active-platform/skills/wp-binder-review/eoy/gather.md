# EOY gather

Gather the EOY data for the evidence pack. For each worksheet and document, follow **Download a file** in `../binder-gatherer.md`.

## 1. Workpaper details

Call `active-workpapers-workpaper-records-get` for each record in `workpapers.csv`, except the records linked to an account with a nil balance in both years in `trial-balance.csv`. Use up to 50 ids in each call. Write `records.md`.

## 2. Worksheets

Call `active-workpapers-worksheets-list` with the binder id. Get all pages. Download and convert the worksheets for these kinds of workpaper. The codes are different in each firm, so match on the worksheet name.

- Tax return worksheet
- Tax reconciliation
- Provision for income tax
- Losses
- Division 7A
- Franking account
- Fixed assets and depreciation
- GST and BAS
- Wages and PAYG withholding
- ATO accounts
- Employee provisions

Download only worksheets with `isInitialised` true. Add each other worksheet that you need to the **Not gathered** list.

Put the rates worksheets, for example TR_1 and TR_2, in each `active-workpapers-worksheets-link` call. The other worksheets take their rates from them. The review does not check the rates worksheets: the firm maintains them centrally.

An extract holds only the sheets that its call names. A formula that reaches a sheet outside the call reads nil. So put worksheets that refer to each other in the same call, and record in `worksheets/extracts.md` the sheets of each downloaded file.

The list above does not name the lead schedules and other sheets that these worksheets read. Do not try to guess them. Download the listed worksheets first. If the script prints `MISSING-SHEETS:`, do **Fill the missing sheets** in `../binder-gatherer.md`.

## 3. Documents

Download and convert these documents. Look first in the attached documents in `records.md`, then in `documents.md`.

- The current-year engagement letter, financial statements and tax return.
- The prior-year tax return.
- A losses schedule.
- Each Division 7A loan agreement.
- Minutes or resolutions for dividends and trust distributions.
- The year-end bank statements.

## 4. Cross-entity items

Do this section only if the binder is in a **cross-entity review**.

Read `trial-balance.csv`, `records.md` and the files in `worksheets/`. Write `cross-entity.md`.
