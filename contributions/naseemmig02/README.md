# Revenue Surged in Q1–Q2 2025, Nearly Doubling the 2024 Average

Amman Digital Market generated 48,701 JOD over 18 months. Revenue held steady between
2,100–2,900 JOD throughout 2024, then spiked in March 2025 (+79%) and June 2025 (+152%)
— the highest month on record at 5,086 JOD. Outside these two months, growth was modest
and frequently negative. The pattern suggests revenue depends on a few large transactions,
not a growing customer base. The business needs consistent order volume across cities to
sustain growth rather than relying on unpredictable spikes.

## How to Run

```bash
DATABASE_URL="postgresql+psycopg://postgres:postgres@127.0.0.1:5433/amman_market" python generate_chart.py
```

Requires: `pandas`, `matplotlib`, `seaborn`, `sqlalchemy`, `psycopg`