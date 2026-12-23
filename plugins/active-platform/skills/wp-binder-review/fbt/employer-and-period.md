# Employer status and period

Check the employer status and the period of one FBT binder. Return review points.

Check that:

- **The employer FBT status is answered.** FB18 cell F11 holds `No` for a taxable employer, or `Yes - Rebatable`, or `Yes - Exempt`. A blank F11 is high severity: the whole return branches on it, and the rebate and capping checks cannot run without it.
- **The period is right.** The binder period ends 31 March of the FBT year, and FB18 agrees with it.

Do not check the rates worksheets, for example TR_1 and TR_2. The firm maintains them centrally.

Also record, for the **summary info**, the number of employee sheets, so the later stages and the manager can see the size of the pack.

Then, if `employer-and-period.<entity type>.md` exists, follow its extra checks too.
