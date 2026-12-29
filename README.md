<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="assets/header-mobile-still.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/header-still.svg">
  <source media="(max-width: 600px)" srcset="assets/header-mobile.svg">
  <img width="100%" src="assets/header.svg" alt="Ashish Hajgude · India · Data Analyst, Data Scientist and Data Engineer · Python, SQL, Power BI and Machine Learning · Turning Data into Actionable Insights">
</picture>

**I’m Ashish, an engineering graduate and former data science intern based in India.** I build Python APIs and use SQL to answer business questions. I’m looking for entry-level **Forward Deployed Engineer**, **Data Engineer** and **Data Analyst** roles.

## ConnectFlow · Delivery support automation

**[Try the live demo](https://ashish2223.github.io/ConnectFlow/)** · [Source code](https://github.com/Ashish2223/ConnectFlow) · [Test results](https://github.com/Ashish2223/ConnectFlow/blob/main/docs/VALIDATION.md)

What happens when a help desk saves a ticket but the confirmation never arrives? I built ConnectFlow so a support operator can retry the request without creating a second ticket.

- **Plan and review.** I integrated Groq to turn plain English into a proposed workflow. The operator can edit the steps before saving and must approve each matching run.
- **Recover from failures.** After a simulated timeout, the retry returned the original ticket receipt. In a separate outage test, the workflow resumed at the failed logistics alert.
- **Notify the team.** I verified that an approved alert reached a real Slack test channel through an incoming webhook. Posting to Slack requires a separate confirmation.

> **Try the recovery flow.** In the demo, select **Neil Das** → **Retry failed step** → **View outbox**. Run **#4** should have one ticket, one alert and one reply draft. The public demo uses fictional orders and resets on refresh. Groq and Slack are optional in the local app.

Python · FastAPI · SQLite · Groq · Slack · [31 Python tests and browser checks](https://github.com/Ashish2223/ConnectFlow/actions/workflows/check.yml)

## Data and machine learning projects

<table>
<tr>
<td width="50%" valign="top">
<a href="assets/projects/fraud.png"><img width="100%" src="assets/projects/model.svg" alt="Open the test results for all three fraud models"></a>
<p><strong><a href="https://github.com/Ashish2223/Real-Time-Credit-Card-Fraud-Detection">Credit card fraud detection</a></strong></p>
<p>XGBoost and Random Forest each detected <strong>80 of 98</strong> fraud cases. XGBoost raised <strong>8 false alarms</strong> compared with 10 for Random Forest. I served the model through FastAPI.</p>
<p>Python · XGBoost · FastAPI · SQLite</p>
<a href="assets/projects/fraud.png">Confusion matrices</a> · <a href="https://github.com/Ashish2223/Real-Time-Credit-Card-Fraud-Detection/blob/main/reports/model_comparison.md">Compare models</a>
</td>
<td width="50%" valign="top">
<a href="assets/projects/discounts.png"><img width="100%" src="assets/projects/retail.svg" alt="Open the original chart of margin by discount band"></a>
<p><strong><a href="assets/projects/retail.md">E-commerce sales &amp; profitability</a></strong></p>
<p>I analyzed <strong>10,840 synthetic orders</strong>. After excluding returns, I found that discounts above 20% covered 8.6% of order lines and accounted for a <strong>$326K loss</strong>.</p>
<p>SQL · Python · Excel · Power BI (DAX)</p>
<a href="assets/projects/discounts.png">Margin chart</a> · <a href="https://github.com/Ashish2223/Ecommerce-Sales-Profitability-Analytics">Repository</a>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Ashish2223/AI-Security"><img width="100%" src="assets/projects/imports.svg" alt="API and CSV imports into SQLite"></a>
<p><strong><a href="https://github.com/Ashish2223/AI-Security">Repeatable data imports</a></strong></p>
<p>I used book IDs and normalized email addresses to identify repeat records. A second import of the sample CSV added <strong>zero rows</strong>.</p>
<p>Python · REST APIs · SQLite</p>
<a href="https://github.com/Ashish2223/AI-Security/blob/main/assignments_submission.zip">Coursework archive · Assignment 1</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Ashish2223/CO2_Emmision_Predicition/blob/main/CO2_Emission_Predcition.ipynb"><img width="100%" src="assets/projects/carbon.svg" alt="Open the CO₂ regression notebook"></a>
<p><strong><a href="https://github.com/Ashish2223/CO2_Emmision_Predicition">CO₂ emissions baseline</a></strong></p>
<p>I split <strong>59,620 records</strong> into training and test sets. Linear regression explained only <strong>2.6%</strong> of the variation in emissions on the test set, giving me a baseline for future models.</p>
<p>pandas · scikit-learn · Jupyter</p>
<a href="https://github.com/Ashish2223/CO2_Emmision_Predicition/blob/main/CO2_Emission_Predcition.ipynb">Read the notebook</a>
</td>
</tr>
</table>

## Technical skills

<table>
<tr><td width="28%"><img src="assets/icons/code.svg" width="30" align="middle" alt=""> <strong>Engineering</strong></td><td>Python, FastAPI, Pydantic, REST APIs, webhooks, JavaScript</td></tr>
<tr><td width="28%"><img src="assets/icons/db.svg" width="30" align="middle" alt=""> <strong>Data pipelines</strong></td><td>SQL joins, CTEs, window functions, SQLite, CSV validation, ETL</td></tr>
<tr><td width="28%"><img src="assets/icons/tools.svg" width="30" align="middle" alt=""> <strong>Testing &amp; delivery</strong></td><td>GitHub Actions, Docker, pytest, unittest, Playwright</td></tr>
<tr><td width="28%"><img src="assets/icons/ml.svg" width="30" align="middle" alt=""> <strong>AI &amp; ML</strong></td><td>Groq, structured LLM outputs, scikit-learn, XGBoost, SHAP</td></tr>
<tr><td width="28%"><img src="assets/icons/analytics.svg" width="30" align="middle" alt=""> <strong>Analysis</strong></td><td>pandas, NumPy, SciPy, cohort analysis, customer segmentation</td></tr>
<tr><td width="28%"><img src="assets/icons/bi.svg" width="30" align="middle" alt=""> <strong>Reporting</strong></td><td>Power BI, DAX, Excel, Matplotlib, star schemas</td></tr>
</table>

## What I want to work on

I want to work directly with the people who use the software I build. I’m especially interested in helping teams connect existing tools, catch data quality issues after a refresh and recover from failed imports.

## GitHub activity

<picture>
  <source media="(max-width: 600px)" srcset="assets/metrics-mobile.svg">
  <img width="100%" src="assets/metrics.svg" alt="Public repositories, stars, contributions, active days, current and longest streaks, and top project languages by bytes">
</picture>

<picture>
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/calendar-dark.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/calendar-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/snake-dark.svg">
  <img width="100%" src="assets/snake-light.svg" alt="Daily GitHub contribution calendar with a snake tracing active dates. Brighter blue cells in dark mode and deeper blue cells in light mode indicate more contributions.">
</picture>

## Connect with me

I’d be glad to discuss an entry-level role or hear how your team handles failed workflows.

[LinkedIn](https://www.linkedin.com/in/ashish-hajgude-089420218/) · [GitHub repositories](https://github.com/Ashish2223?tab=repositories)

<img src="assets/footer.svg" width="100%" alt="">
