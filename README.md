# EVE Online and Real World Financial Market Analysis

## Project Overview

For this project, we compare the EVE Online economy with real world financial markets like the S&P 500, Bitcoin, and Ethereum.

We wanted to see if there are any relationships between the two economies, compare their volatility, and explore whether machine learning could help predict future changes in EVE's economic indexes.

## Datasets

We worked with the following data:

1. EVE Online economic indexes
2. S&P 500 using SPY
3. Bitcoin using BTC USD
4. Ethereum using ETH USD

The financial market data was converted into monthly observations so it could be compared with EVE's economic data.

## Analysis and Methods

We performed the following experiments:

1. Data cleaning and preprocessing
2. Monthly return comparisons
3. Pearson and Spearman correlation analysis
4. Statistical significance testing
5. Volatility comparisons
6. Rolling volatility analysis
7. Lead and lag analysis
8. Machine learning classification
9. Feature importance analysis
10. Hyperparameter tuning and time series validation

## Machine Learning Models

We tested four machine learning algorithms:

1. Logistic Regression
2. Random Forest
3. Support Vector Machine
4. K Nearest Neighbors

The models were used to predict whether an EVE economic index would increase or not increase the following month.

## Main Findings

1. Cryptocurrency markets showed substantially higher volatility than SPY.
2. EVE's economic indexes had different levels of volatility.
3. Most direct monthly return correlations between EVE and real world markets were weak.
4. EVE's own historical returns were more useful to the tested models than external financial market returns.
5. Random Forest achieved the highest final testing balanced accuracy among the tuned models at approximately 57.93%.

The prediction results were modest, so further research would be needed to improve reliability.

## Repository Structure

```text
Eve-Online-Real-World-Analysis/
│
├── data/
│   ├── eve/
│   ├── stocks/
│   └── processed/
│
├── graphs/
├── notebooks/
├── presentation/
├── report/
├── README.md
└── .gitignore
```

## Tools Used

Python, Google Colab, Pandas, NumPy, Matplotlib, Seaborn, Scikit Learn, and YFinance.

## Limitations

Our analysis is based on historical data and does not establish causation between the two economies. Machine learning performance was modest, and the final testing period had already been examined during earlier exploratory experiments.

## Conclusion

Our project explores the similarities and differences between EVE Online's economy and real world financial markets. Although we found some interesting volatility patterns, the results suggest that EVE's own historical economic data was more useful for our prediction models than the external financial market data we tested.
