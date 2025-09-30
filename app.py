import streamlit as st
import yfinance as yf
import plotly.graph_objs as go
import pandas as pd
from datetime import datetime

# Set page configuration
st.set_page_config(page_title="Stock Price Analyzer", layout="wide")

# Title and description
st.title("📈 Stock Price Analyzer")
st.markdown("Analyze historical stock data with interactive visualizations")

# Sidebar for user inputs
st.sidebar.header("User Input Parameters")

# Stock ticker input
ticker = st.sidebar.text_input("Enter Stock Ticker Symbol", "AAPL")

# Date range selection
today = datetime.today().date()
start_date = st.sidebar.date_input("Start Date", pd.to_datetime("2020-01-01").date())
end_date = st.sidebar.date_input("End Date", today)

# Analysis type selection
analysis_type = st.sidebar.radio(
    "Select Analysis Type",
    ["Line Chart", "Candlestick Chart", "Moving Average Overlay"]
)

# Option to show raw data
show_data = st.sidebar.checkbox("Show Raw Data")


# Function to fetch stock data with caching
@st.cache_data
def fetch_data(ticker_symbol, start, end):
    """
    Fetch stock data for the given ticker symbol and date range.
    
    Parameters:
    ticker_symbol (str): Stock ticker symbol (e.g., 'AAPL', 'MSFT')
    start (datetime): Start date for data retrieval
    end (datetime): End date for data retrieval
    
    Returns:
    pandas.DataFrame: DataFrame containing stock data or None if error occurs
    """
    try:
        data = yf.download(ticker_symbol, start=start, end=end)
        if data.empty:
            st.error(f"No data found for ticker '{ticker_symbol}'. Please check the symbol and try again.")
            return None
        return data
    except Exception as e:
        st.error(f"Error fetching data: {e}")
        return None


# Function to plot line chart
def plot_line_chart(data):
    """
    Plot a line chart of closing prices.
    
    Parameters:
    data (pandas.DataFrame): Stock data DataFrame
    """
    st.subheader("Stock Price Over Time (Line Chart)")
    st.line_chart(data["Close"])


# Function to plot candlestick chart
def plot_candlestick(data):
    """
    Plot a candlestick chart using Plotly.
    
    Parameters:
    data (pandas.DataFrame): Stock data DataFrame
    """
    st.subheader("Stock Price Over Time (Candlestick Chart)")
    fig = go.Figure(data=[go.Candlestick(
        x=data.index,
        open=data['Open'],
        high=data['High'],
        low=data['Low'],
        close=data['Close'],
        name="Candlestick"
    )])
    
    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Price (USD)",
        xaxis_rangeslider_visible=False,
        height=500
    )
    
    st.plotly_chart(fig, use_container_width=True)


# Function to calculate and plot moving averages
def plot_moving_averages(data):
    """
    Calculate moving averages and plot them with the closing price.
    
    Parameters:
    data (pandas.DataFrame): Stock data DataFrame
    """
    st.subheader("Stock Price with Moving Averages")
    
    # Calculate moving averages
    data = data.copy()
    data['MA20'] = data['Close'].rolling(window=20).mean()
    data['MA50'] = data['Close'].rolling(window=50).mean()
    data['MA200'] = data['Close'].rolling(window=200).mean()
    
    # Plot using Plotly for better customization
    fig = go.Figure()
    
    # Add closing price
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data['Close'],
        mode='lines',
        name='Close',
        line=dict(color='blue', width=1)
    ))
    
    # Add moving averages
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data['MA20'],
        mode='lines',
        name='20-Day MA',
        line=dict(color='orange', width=1.5)
    ))
    
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data['MA50'],
        mode='lines',
        name='50-Day MA',
        line=dict(color='green', width=1.5)
    ))
    
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data['MA200'],
        mode='lines',
        name='200-Day MA',
        line=dict(color='red', width=1.5)
    ))
    
    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Price (USD)",
        height=500,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    
    st.plotly_chart(fig, use_container_width=True)


# Function to display key metrics
def display_metrics(data):
    """
    Display key stock metrics using Streamlit's metric component.
    
    Parameters:
    data (pandas.DataFrame): Stock data DataFrame
    """
    st.subheader("Key Metrics")
    
    # Calculate metrics
    latest_price = data['Close'].iloc[-1]
    if isinstance(latest_price, pd.Series):
        latest_price = latest_price.iloc[0]
    
    opening_price = data['Open'].iloc[0]
    if isinstance(opening_price, pd.Series):
        opening_price = opening_price.iloc[0]
    
    highest_price = data['High'].max()
    if isinstance(highest_price, pd.Series):
        highest_price = highest_price.iloc[0]
    
    lowest_price = data['Low'].min()
    if isinstance(lowest_price, pd.Series):
        lowest_price = lowest_price.iloc[0]
    
    price_change = latest_price - opening_price
    percent_change = (price_change / opening_price) * 100
    
    # Create columns for metrics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Latest Close", f"${latest_price:.2f}", f"{price_change:.2f} ({percent_change:.2f}%)")
        st.metric("Opening Price (First Day)", f"${opening_price:.2f}")
    
    with col2:
        st.metric("Highest Price", f"${highest_price:.2f}")
        st.metric("Lowest Price", f"${lowest_price:.2f}")
    
    with col3:
        # Calculate additional metrics
        avg_volume = data['Volume'].mean()
        if isinstance(avg_volume, pd.Series):
            avg_volume = avg_volume.iloc[0]
            
        latest_volume = data['Volume'].iloc[-1]
        if isinstance(latest_volume, pd.Series):
            latest_volume = latest_volume.iloc[0]
        
        st.metric("Average Volume", f"{avg_volume:.0f}")
        st.metric("Latest Volume", f"{latest_volume:.0f}")


# Main function to run the app
def main():
    # Validate date range
    if start_date > end_date:
        st.error("Error: Start date cannot be after end date.")
        return
    
    # Fetch data
    data = fetch_data(ticker, start_date, end_date)
    
    if data is not None and not data.empty:
        # Display company info
        try:
            ticker_info = yf.Ticker(ticker).info
            company_name = ticker_info.get('longName', ticker)
            st.subheader(f"{company_name} ({ticker})")
        except:
            st.subheader(f"Stock Data for {ticker}")
        
        # Display metrics
        display_metrics(data)
        
        # Show raw data if checkbox is selected
        if show_data:
            with st.expander("Raw Data"):
                st.dataframe(data)
        
        # Display selected visualization
        if analysis_type == "Line Chart":
            plot_line_chart(data)
        elif analysis_type == "Candlestick Chart":
            plot_candlestick(data)
        elif analysis_type == "Moving Average Overlay":
            plot_moving_averages(data)


# Run the main function
if __name__ == "__main__":
    main()