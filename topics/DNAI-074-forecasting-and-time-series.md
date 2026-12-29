# DNAI-074 — Forecasting and Time Series

## 1. Identity and place in the book
- **Part / position:** Part 5 — Learning from data; seventeenth concept.
- **Prerequisites:** DNAI-058 Analytics; DNAI-062 Functions, Graphs and Change; DNAI-065 Probability; DNAI-066 Distributions; DNAI-068 Descriptive Statistics; DNAI-069 Estimation and Uncertainty; DNAI-071 Correlation, Regression and Causation.
- **Previous and next:** DNAI-073 → DNAI-074 → DNAI-075 Decision Analysis.
- **Required visual header label:** `LEARNING FROM DATA • DNAI-074`.

## 2. Teaching responsibility
- **Teaching shape:** Process / explanatory.
- **Why this concept needs its own page:** Many important decisions depend on what may happen next, and observations indexed by time have structure that ordinary unordered data may not capture.
- **Central idea:** Forecasting uses past and present information to estimate future outcomes; time-series analysis studies observations ordered over time, including trend, seasonality, cycles and irregular variation.
- **Beginner-friendly explanation:** A **time series** is a sequence of observations recorded in time order, often at regular intervals. Its pattern may include a long-term **trend**, repeating **seasonality**, longer or less regular **cycles**, and irregular variation or noise. Forecasting uses these patterns and relevant explanatory information to estimate future values. A forecast should be made for a defined horizon and updated as new evidence arrives. Forecasts are not certainties: a range or prediction interval can communicate uncertainty, and performance should be evaluated using data that would genuinely have been available at the time of each forecast.
- **Why it matters:** Forecasts support planning for demand, staffing, inventory, capacity and risk, but poor evaluation can make an unreliable method appear accurate.
- **Example:** A retailer forecasts weekly demand. The series shows a rising trend and a seasonal increase before a holiday. The forecast includes a range, and the team checks errors on later weeks not used to fit the model.
- **Limits / common confusion:** A trend may change; seasonality may shift; unusual events can break historical patterns. Randomly shuffling time-ordered data into train/test sets can leak future information into the past. A forecast is not a causal explanation, and uncertainty generally grows with the forecast horizon.
- **Remember:** A forecast is a conditional estimate of the future, not a promise that the past will repeat.

### Conceptual completeness check
- Define a time series and explain why order matters.
- Distinguish trend, seasonality, cycles and irregular variation.
- Explain forecast horizon and uncertainty.
- Introduce time-aware evaluation and avoiding future-data leakage.
- Distinguish forecasting from causal explanation.

## 3. Boundaries and coherence
- **This page teaches:** Time-ordered data, common temporal patterns, forecasting logic, horizon and uncertainty.
- **It does not teach:** Detailed forecasting algorithms, advanced decomposition, specialised signal processing or the complete ML forecasting lifecycle.
- **Earlier ideas:** Analytics, functions, probability, distributions, descriptive statistics, estimation and regression.
- **Later ideas:** Decision analysis (DNAI-075), followed by machine-learning problem framing and model methods in Part 6.
- **Related boundaries:** DNAI-058 introduces predictive questions broadly; DNAI-074 focuses on forecasting values over time. DNAI-071 introduces regression and association; time-series forecasting must respect temporal order. DNAI-086 data leakage later applies specifically to ML training and evaluation; this page introduces the basic time-ordering hazard.
- **Sequence hand-off:** Forecasts provide uncertain evidence about possible futures; decision analysis combines that evidence with objectives, alternatives and consequences.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A time series contains patterns that can inform a forecast, but the future remains uncertain.
- **Main visual:** A time-ordered line showing trend, repeating seasonal variation and irregular noise, followed by a forecast region with a widening uncertainty band.
- **Reading path:** Historical observations → identify temporal patterns → forecast horizon → future estimate and uncertainty.
- **Essential labels:** TIME SERIES; TREND; SEASONALITY; FORECAST; UNCERTAINTY.
- **Takeaway:** Forecasts extend evidence forward in time; they must be tested and interpreted with uncertainty.
- **Must show:** Time order and the separation between observed history and forecast values.
- **Must not imply:** Forecasts are certain, all time series have seasonality, or a forecast explains why a change occurred.
- **Omit:** Algorithm names, formulae and tool-specific workflows.
- **Density:** One annotated series with a restrained forecast extension; prioritise time order and uncertainty.

## 5. Companion reader page
Explain trend, seasonality, cycles and irregular variation; describe forecast horizons, prediction intervals and rolling-origin/backtesting intuition. Discuss changing patterns, unusual events, baseline comparisons and temporal leakage. Link DNAI-058, DNAI-069, DNAI-071, DNAI-075 and DNAI-086.

## 6. Review and approval
- Teaching text: Author-approved for editorial content.
- Architecture and boundary review: Author-approved as part of the integrated Part 5 sequence.
- Visual brief: Author-approved for editorial direction; Part 5 label `LEARNING FROM DATA • DNAI-074` is author-confirmed.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 27 December 2026.

## 7. Production record
Editorial content and visual direction are author-approved. The author-confirmed Part 5 label is `LEARNING FROM DATA • DNAI-074`. DNAI-074 is authorised for evaluation-only image generation; this does not release book-wide production.
