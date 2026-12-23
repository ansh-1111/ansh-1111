# Hotel cancellation risk | Python classification

**Created 24 December 2026** · Anshul Pundhir · Python and scikit-learn

Can a reservations team focus limited reminder capacity on bookings most likely to cancel?

![Shortlist comparison](shortlist.png)

**Synthetic data.** A logistic regression ranked 2,006 held-out bookings from July to December 2025. The monthly top fifth included 399 reservations. Of those, 61.2% cancelled versus 30.8% expected at random. ROC AUC was 0.747. The rule is evaluated in monthly batches after bookings are collected. Real-time outreach would need a different threshold and eligibility window.

[Notebook](analysis.ipynb) · [Python script](run.py) · [Tableau data](booking_scores.csv)

## Tableau exercise
Place month on Columns and AVG(cancelled) on Rows. Compare the overall rate with AVG(IF [selected] THEN [cancelled] END). Format both as percentages and add a channel filter. The selected flag was computed across channels before filtering.

## Interview question
Why does identifying likely cancellations not prove reminders prevent them? Design a randomized test and name a guest-experience guardrail.
