# Revenue Surged in Q1–Q2 2025, Nearly Doubling the 2024 Average

Amman Digital Market generated 48,701 JOD over 18 months. Revenue held steady between
2,100–2,900 JOD throughout 2024, then spiked in March 2025 (+79%) and June 2025 (+152%)
— the highest month on record at 5,086 JOD. Outside these two months, growth was modest
and frequently negative. The pattern suggests revenue depends on a few large transactions,
not a growing customer base. The business needs consistent order volume across cities to
sustain growth rather than relying on unpredictable spikes.

## Why a Time-Series Chart Instead of a Histogram

A histogram would show the distribution of revenue values but lose the time dimension entirely — you would see that most months cluster around 2,500 JOD but have no idea when the spikes happened or in what direction the trend is moving. The line chart preserves sequence, making it immediately clear that the spikes are recent and accelerating. The signed area fill on the MoM panel adds a second layer: the reader sees not just what revenue was, but whether momentum was building or fading at each point in time.

## Chart Quality Checklist

- ✅ Finding-based title — states the insight, not just "Monthly Revenue"
- ✅ Labeled axes with units (JOD, %)
- ✅ Colorblind-safe palette (#0072B2, #009E73, #D55E00)
- ✅ No chart junk — no 3D effects, minimal gridlines (horizontal only), no decorative elements
- ✅ Key data points annotated — peak revenue months and outlier MoM spikes labeled
- ✅ Saved with `fig.savefig('chart.png', dpi=150, bbox_inches='tight')`

## How to Run

```bash
DATABASE_URL="postgresql+psycopg://postgres:postgres@127.0.0.1:5433/amman_market" python generate_chart.py
```

Requires: `pandas`, `matplotlib`, `seaborn`, `sqlalchemy`, `psycopg`