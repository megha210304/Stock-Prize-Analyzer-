# Stock Price Analyzer

A Streamlit web application for analyzing historical stock price data with interactive visualizations.

<img width="1903" height="877" alt="image" src="https://github.com/user-attachments/assets/caec9bda-c1a3-4b29-a8d2-d5992e3eb861" />


## Features

- **Stock Data Retrieval**: Fetch historical stock data using the yfinance library
- **Interactive Visualizations**:
  - Line Chart: Simple visualization of closing prices over time
  - Candlestick Chart: Detailed OHLC (Open-High-Low-Close) visualization
  - Moving Average Overlay: Technical analysis with 20, 50, and 200-day moving averages
- **Key Metrics**: Display important stock metrics including latest price, price change, highest/lowest prices, and volume information
- **Raw Data View**: Option to view the underlying data in tabular format

## Installation

1. Clone this repository or download the source code

2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your default web browser.

### User Interface

- **Sidebar**:
  - Enter a stock ticker symbol (e.g., "AAPL" for Apple Inc.)
  - Select date range for analysis
  - Choose visualization type
  - Toggle raw data display

- **Main Area**:
  - Company information and key metrics
  - Selected visualization
  - Raw data table (if enabled)

## Dependencies

- streamlit: Web application framework
- yfinance: Yahoo Finance API wrapper for stock data
- plotly: Interactive visualization library
- pandas: Data manipulation and analysis

## License

This project is open-source and available for personal and educational use.
