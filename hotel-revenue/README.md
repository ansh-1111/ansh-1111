# Hotel revenue and occupancy | Five properties

**Did occupancy improve, or did we change the definition of an available room?** For 1–24 December 2026, the same bookings give 74.5% occupancy across all rooms and 78.3% when 591 out-of-order room nights are excluded. The higher percentage alone says nothing about new demand.

![Hotel revenue dashboard showing the portfolio and property breakdown](preview.jpg)

### Try the comparison

[Download the standalone dashboard](https://raw.githubusercontent.com/ansh-1111/ansh-1111/main/hotel-revenue/index.html) using Save As, then open index.html in a browser. It runs locally without a server. All five properties and their daily operating figures are simulated with a fixed seed.

1. Leave the default date and month-to-date period in place. Switch the room availability definition. Occupancy and RevPAR change while revenue and average daily rate stay constant.
2. Select Cedar Court to explore the largest budget shortfall. Compare room revenue with the other departments before attributing the gap to pricing.
3. Switch to fiscal year to date (April start). Export the daily CSV to inspect one row per property and date, including the prior-year comparison period. Filter to one period before reconciling totals.

### Reproduce the measures in Tableau Desktop

Connect to the exported CSV. Set date to Date and create a Boolean parameter named Exclude OOO. Create these four calculated fields separately using the CSV column names.

```
// Available room nights
SUM([rooms]) - IF [Exclude OOO] THEN SUM([ooo]) ELSE 0 END

// Occupancy
IF [Available room nights] > 0 THEN SUM([sold]) / [Available room nights] END

// ADR
IF SUM([sold]) > 0 THEN SUM([roomRevenue]) / SUM([sold]) END

// RevPAR
IF [Available room nights] > 0 THEN SUM([roomRevenue]) / [Available room nights] END
```

Format occupancy as a percentage and amounts in INR. Divide portfolio totals instead of averaging hotel percentages so a small property does not carry the same weight as a large one. Budget comparisons cover elapsed days only. The dashboard itself uses HTML, CSS and JavaScript.

### Run the optional browser tests

From this folder, run the following commands with Python installed.

```sh
python -m pip install playwright
python -m playwright install chromium
python test_dashboard.py
```

The tests exercise 48 filter combinations, check the CSV export and verify that the dashboard fits a 380-pixel viewport.
