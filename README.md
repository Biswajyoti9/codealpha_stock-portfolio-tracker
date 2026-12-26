# codealpha_stock-portfolio-tracker

A simple **Stock Portfolio Tracker** built using Python.

## About the Project

This command-line program lets users enter stock symbols and quantities, calculates the value of each holding, and displays the total portfolio value.

## Features

- Supports multiple stock symbols.
- Accepts stock quantities from the user.
- Combines repeated entries for the same stock.
- Calculates individual stock values and the total portfolio value.
- Validates stock symbols and quantities.
- Optionally exports portfolio details to `portfolio.csv`.

## Supported Stocks

- AAPL — $180 per share
- TSLA — $250 per share
- GOOG — $140 per share
- MSFT — $400 per share
- AMZN — $170 per share

**Note:** These are hardcoded example prices in the program, not live market prices.

## Requirements

- Python 3.x

## How to Run

```bash
python stock_tracker.py
```

Enter stock symbols and quantities when prompted. Type `done` when finished. Choose `y` when asked if you want to save the results to `portfolio.csv`.

## Technologies Used

- Python
- CSV module

## Author

[Biswajyoti9](https://github.com/Biswajyoti9)
