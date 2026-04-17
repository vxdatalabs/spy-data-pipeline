import pandas as pd
import sqlite3
import yfinance as yf
import matplotlib.pyplot as plt


# ----------------------------
# 1. FETCH DATA
# ----------------------------
def fetch_data(ticker="SPY"):
    df = yf.download(ticker, period="1mo", interval="1d")
    df.columns = [col[0] for col in df.columns]
    df = df.reset_index()
    df.columns = df.columns.str.lower()
    df = df.dropna()
    return df


# ----------------------------
# 2. TRANSFORM
# ----------------------------
def add_features(df):
    df["ma_5"] = df["close"].rolling(5).mean()
    df["ma_10"] = df["close"].rolling(10).mean()
    df["price_change"] = df["close"].pct_change()
    return df


# ----------------------------
# 3. STORE
# ----------------------------
def store_data(df, db_name="data.db"):
    conn = sqlite3.connect(db_name)
    df.to_sql("market_data", conn, if_exists="replace", index=False)
    conn.close()


# ----------------------------
# 4. LOAD
# ----------------------------
def load_data(db_name="data.db"):
    conn = sqlite3.connect(db_name)
    df = pd.read_sql("SELECT * FROM market_data", conn)
    conn.close()
    return df


# ----------------------------
# 5. SIGNALS
# ----------------------------
def generate_signals(df):
    df["prev_ma5"] = df["ma_5"].shift(1)
    df["prev_ma10"] = df["ma_10"].shift(1)

    df["signal"] = 0

    df.loc[
        (df["ma_5"] > df["ma_10"]) &
        (df["prev_ma5"] <= df["prev_ma10"]),
        "signal"
    ] = 1

    df.loc[
        (df["ma_5"] < df["ma_10"]) &
        (df["prev_ma5"] >= df["prev_ma10"]),
        "signal"
    ] = -1

    return df


# ----------------------------
# 6. BACKTEST
# ----------------------------
def backtest(df):
    df["position"] = df["signal"]
    df["position"] = df["position"].replace(0, pd.NA)
    df["position"] = df["position"].ffill().fillna(0)

    df["returns"] = df["close"].pct_change()
    df["strategy_returns"] = df["position"].shift(1) * df["returns"]

    df["cum_market"] = (1 + df["returns"]).cumprod()
    df["cum_strategy"] = (1 + df["strategy_returns"]).cumprod()

    return df


# ----------------------------
# 7. PLOT
# ----------------------------
def plot_results(df, ticker="SPY"):
    buy = df[df["signal"] == 1]
    sell = df[df["signal"] == -1]

    plt.figure(figsize=(10,6))
    plt.plot(df["date"], df["close"], label="Price")
    plt.plot(df["date"], df["ma_5"], label="MA 5")
    plt.plot(df["date"], df["ma_10"], label="MA 10")

    plt.scatter(buy["date"], buy["close"], marker="^", s=120, label="Buy")
    plt.scatter(sell["date"], sell["close"], marker="v", s=120, label="Sell")

    plt.title(f"{ticker} Strategy")
    plt.legend()
    plt.xticks(rotation=45)
    plt.grid()
    plt.tight_layout()
    plt.savefig("price_chart.png")

    plt.figure(figsize=(10,6))
    plt.plot(df["date"], df["cum_market"], label="Market")
    plt.plot(df["date"], df["cum_strategy"], label="Strategy")

    plt.title("Performance")
    plt.legend()
    plt.grid()
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("strategy_performance.png")


# ----------------------------
# MAIN PIPELINE
# ----------------------------
def run_pipeline(ticker="SPY"):
    df = fetch_data(ticker)
    df = add_features(df)
    store_data(df)

    df = load_data()
    df = generate_signals(df)
    df = backtest(df)

    plot_results(df, ticker)

    print(df[["date", "cum_market", "cum_strategy"]].tail())


if __name__ == "__main__":
    run_pipeline("SPY")