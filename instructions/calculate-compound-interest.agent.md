- Use `tools/compound_interest.py` to calculate a final balance and interest earned at a constant annual rate with periodic compounding.
- Obtain the principal, annual rate as a percentage, compounding frequency per year, and total time in years; ask for any missing inputs.
- Require finite, nonnegative principal, annual rate, and years, and a positive integer compounding frequency; do not silently substitute invalid values.
- Convert a duration in years and months to years using `years + months / 12`; use enough decimal precision to preserve the requested period.
- Run from the repository root in PowerShell: `python .\tools\compound_interest.py <principal> <annual_rate_percent> <compounds_per_year> <years>`.
  + Example: `python .\tools\compound_interest.py 15847 7.34 12 8.583333333333333` returns a final amount of `$29697.95` and interest earned of `$13850.95`.
- The tool uses `principal * (1 + annual_rate / 100 / compounds_per_year) ** (compounds_per_year * years)`; fractional periods use this exponent directly, not a whole-period-only convention.
- Report the inputs, final amount, and interest earned to two decimal places; preserve the user's currency rather than assuming the tool's dollar sign applies to every currency.
- Report execution or validation errors explicitly; do not present a result if the tool fails or returns a non-finite value.
