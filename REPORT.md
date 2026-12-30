# Data-Driven Retail Sales Performance Analysis

## 1. Objective
To replace guesswork with evidence on what drives retail sales. This adapts the structure of the Social Engagement brief to retail sales data.

## 2. Data
73,000 sales records, 8 stores, January 2023 to December 2024.

## 3. Method
- Cleaning: converted mixed date formats, swapping day and month in cells that had been read month-first (an assumption).
- Performance score: 50% revenue, 30% units, 20% store rating (weights chosen by the author), each min-max scaled.
- Testing: Welch t-test on revenue per sale, 5% significance.
- Forecast: 3-month moving average.
- Dashboard: Streamlit.

## 4. Results
- Total revenue: 4,113 crore (assuming rupees).
- Laptops score highest (0.905) and Athletics lowest (0.064). The score stretches small gaps: their revenues differ by about 6%.
- Category revenue is nearly equal (817 to 832 crore).
- Promotion (p = 0.68), customer type (p = 0.65) and holiday (p = 0.39) show no significant difference in revenue per sale.
- Next month forecast: about 172 crore. Error over the last 6 months: 2.1%.

| Region | Stores | Revenue (crore) | Per store (crore) |
|---|---|---|---|
| East | 1 | 511 | 511 |
| North | 1 | 522 | 522 |
| South | 3 | 1,539 | 513 |
| West | 3 | 1,541 | 514 |

## 5. Recommendations
1. Compare regions by revenue per store, not total revenue.
2. Review promotion spending: these data show no lift per sale. Run a controlled test before changing it.
3. Check Athletics stock and pricing, keeping in mind the gap is small.

## 6. Limitations
- No comments, shares or saves, so sentiment analysis, virality and hashtag trends are not included.
- The comparisons are observational, not controlled experiments.
- The data look synthetic (one product ID appears under several categories).
