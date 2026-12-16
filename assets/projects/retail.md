# E-commerce sales & profitability

**When should a retail team review a discount?** In this synthetic dataset, profit margin turned negative in both discount bands above 20%. That makes those promotions a useful starting point for a pricing review.

![Profit margin falls from 29.4% at full price to −39.0% in the deepest discount band](discounts.png)

## How I measured it

I excluded returns and grouped 30,395 order lines from 10,840 orders by discount band. I calculated each margin by dividing total profit by total sales within that band. This gives larger orders their appropriate weight.

| Discount | Order lines | Total profit | Margin |
| --- | ---: | ---: | ---: |
| None | 15,401 | $1,467,453.62 | 29.36% |
| 1–10% | 9,582 | $703,797.57 | 24.21% |
| 11–20% | 2,812 | $83,664.40 | 11.24% |
| 21–30% | 1,010 | −$66,488.86 | −12.79% |
| 31% and above | 1,590 | −$259,686.44 | −38.97% |

The two deepest discount bands accounted for **8.6% of order lines** and a combined loss of **$326,175.30**. A discount cap could change how much customers buy. I would test the effect on sales volume and repeat purchases before recommending a permanent policy.

## Analysis files

I used SQLite and Python to prepare the analysis, an Excel workbook for pricing scenarios, and a star schema with DAX measures for Power BI. The chart above comes from the Python analysis. The synthetic data covers 2022–2025 and includes an intentionally modeled discount problem.

[Project repository outline](https://github.com/Ashish2223/Ecommerce-Sales-Profitability-Analytics) · [Back to my profile](../../README.md)
