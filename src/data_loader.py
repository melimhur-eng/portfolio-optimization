import yfinance as yf
import pandas as pd

from src.config import (
    TICKERS,
    START_DATE,
    END_DATE,
    RAW_DATA_DIR,
)


def download_asset(ticker: str) -> pd.DataFrame:
    """
    Download one asset from Yahoo Finance.
    """

    try:

        df = yf.download(
            ticker,
            start=START_DATE,
2            end=END_DATE,
            auto_adjust=False,
            progress=False,
        )

        if df.empty:
            raise ValueError(f"No data found for {ticker}")

        df.reset_index(inplace=True)

        df["Ticker"] = ticker

        return df

    except Exception as e:
        print(f"Error downloading {ticker}: {e}")

        return pd.DataFrame()


def save_asset(df: pd.DataFrame, ticker: str):

    file_path = RAW_DATA_DIR / f"{ticker}.csv"

    df.to_csv(file_path, index=False)

    print(f"Saved {ticker} to {file_path}")


def download_all_assets():

    all_data = {}

    for ticker in TICKERS:

        print(f"Downloading {ticker}...")

        df = download_asset(ticker)

        if not df.empty:

            save_asset(df, ticker)

            all_data[ticker] = df

    return all_data


if __name__ == "__main__":
    download_all_assets()