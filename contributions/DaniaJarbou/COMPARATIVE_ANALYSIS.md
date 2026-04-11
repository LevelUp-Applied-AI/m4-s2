# Comparative Analysis: Dania Jarbou & Jumana Melhem

## 1. My KPI (Dania)
**KPI:** Distribution of Weekly Study Hours.
**Why:** I chose this KPI from the "Student Performance" project to understand the central tendency and distribution of student academic commitment. Identifying whether the study load is balanced or skewed is crucial for educational insights. I used a Histogram with a KDE overlay, along with Mean and Median lines, to clearly visualize the density and average of study habits across the student population.


## 2. My Partner's KPI and Selection (Jumana )
**KPI:** Average Order Value (AOV) per Product Category.
**Why:** She independently chose this KPI from a completely different project focused on "Amman Digital Market"  because it identifies the most "lucrative" segments of the market. Understanding which categories drive higher transaction values is essential for any business-oriented data engineering task.

## 3. Where We Agreed
Despite working on **completely different datasets and domains** (Education vs. Retail), we agreed on the importance of **Statistical Distribution**. Both of us realized that looking at "totals" isn't enough; we needed to see the "distribution" (in my case) and the "average" (in theirs) to provide actionable insights. We also both prioritized "Publication Quality" by removing chart junk and using professional color palettes (Blue-KDE and Viridis).

## 4. Where We Disagreed (Diverse Focus)
- **Domain Intent:** My analysis was **Academic/Sociological**, focused on student behavior. Jumana’s analysis was  **Commercial/Financial**, focused on revenue-per-order and market leadership.
 
- **Aggregation Methods:** My project focused on handling the frequency distribution of a single continuous variable (`study_hours_weekly`) and managing missing data (`dropna`).
My partner’s project  required complex data processing to group items by `order_id` and identify the  highest-value dominant category. 

- **Visual Interpretation:** I used central tendency (Mean vs. Median) to show the "Normal Distribution" of the data., whereas my partner used categorical ranking as her primary visual cue (sorting from highest to lowest AOV)

## 5. What We Learned
Comparing these two separate projects taught us that **Data Science is highly contextual**. The same toolset (Python, Seaborn, Pandas) can be used to solve a social/academic problem in one instance and a business/revenue problem in the next.
 Seeing my partner's ranking chart made me realize I could apply similar categorical aggregations to my project (e.g., comparing Average Study Hours across different grade levels). Furthermore, her deep dive into *why* "Books" dominated the AOV highlighted the importance of looking beyond the numbers to understand the real-world logic driving them.