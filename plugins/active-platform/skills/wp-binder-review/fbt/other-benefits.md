# Other benefits and employee contributions

Check the non-car benefits and the employee contributions of one FBT binder. Return review points.

Check that:

- **Car parking.** The daily value is at or above the car parking threshold in the rates file, a commercial parking station within 1 km charges more than the threshold, and the number of days and spaces is reasonable. Car parking is an excluded benefit, so it must not appear in any employee's reportable amount; if it does, that is high severity.
- **Loans.** The taxable value is the notional interest at the benchmark interest rate in the rates file, worked out on the daily balance of the loan, less the interest actually charged. A loan drawn or repaid during the year therefore does not reconcile to its year-end balance times the rate; that alone is not a finding. The otherwise deductible reduction applies only where a declaration supports it. A wrong benchmark rate is high severity.
- **Expense payments.** Reductions and the otherwise deductible rule are supported by employee declarations, and the GST-inclusive gross value is used.
- **Housing and LAFHA.** The housing indexation factor for the employee's state, from the rates file, is applied. LAFHA is reduced by the reasonable food components in the rates file, and exempt accommodation is claimed only with declarations.
- **Entertainment.** The valuation method is stated and applied consistently: the 50/50 split, a 12-week register, or actual. Meal entertainment under the 50/50 or register method is excluded from reportable amounts, and is an entity-level benefit that sits on no employee sheet. Where the employer is income tax exempt, entertainment is handled under Item 23L.
- **Employee contributions.** Each contribution is recorded, reduces the taxable value of the benefit it relates to, and carries GST of 1/11 where the benefit was taxable. A contribution that does not reduce the taxable value is high severity.

  **Separate a cash contribution from a journal one before you look for a journal.** The pack's Journal Required block is wired only to the loan-account reimbursement field — FB10 `$J$80`, and FB10 C98 says as much — so a contribution paid in cash produces no journal **by design**, and its absence is not a finding. A contribution made by journal, or one booked against the loan account, must have the journal posted: the contribution to assessable income and the GST to the GST account, and a missing one there is high severity. Where the binder has no ledger source attached, no journal can be posted from the binder at all; say that in the review point rather than only noting the journal is missing.

Substantiation is the usual issue in this stage. Where a declaration, logbook or valuation is missing, raise that as the review point for the preparer rather than assuming the figure is wrong.

Then, if `other-benefits.<entity type>.md` exists, follow its extra checks too.
