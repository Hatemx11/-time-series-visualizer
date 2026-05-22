import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

sns.set_style("white")

# Import data
df = pd.read_csv(
    "fcc-forum-pageviews.csv",
    parse_dates=["date"],
    index_col="date"
)

# Clean data (remove top and bottom 2.5%)
df = df[
    (df["value"] >= df["value"].quantile(0.025)) &
    (df["value"] <= df["value"].quantile(0.975))
]


# ---------------- LINE PLOT ----------------
def draw_line_plot():
    fig, ax = plt.subplots(figsize=(12, 6))

    ax.plot(df.index, df["value"], color="red", linewidth=1)

    ax.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")

    plt.tight_layout()
    fig.savefig("line_plot.png")
    return fig


# ---------------- BAR PLOT ----------------
def draw_bar_plot():
    df_bar = df.copy()

    df_bar["year"] = df_bar.index.year
    df_bar["month"] = df_bar.index.month

    df_bar = df_bar.groupby(["year", "month"])["value"].mean().unstack()

    # FORCE correct month order
    df_bar = df_bar[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]]

    months = [
        "Jan", "Feb", "Mar", "Apr", "May", "Jun",
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ]

    fig = df_bar.plot(kind="bar", figsize=(12, 6)).figure

    plt.xlabel("Years")
    plt.ylabel("Average Page Views")
    plt.legend(months, title="Months")

    plt.tight_layout()
    fig.savefig("bar_plot.png")
    return fig


# ---------------- BOX PLOT ----------------
def draw_box_plot():
    df_box = df.copy().reset_index()

    df_box["year"] = df_box["date"].dt.year
    df_box["month"] = df_box["date"].dt.month

    month_map = {
        1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr",
        5: "May", 6: "Jun", 7: "Jul", 8: "Aug",
        9: "Sep", 10: "Oct", 11: "Nov", 12: "Dec"
    }

    df_box["month_label"] = df_box["month"].map(month_map)

    order = [
        "Jan", "Feb", "Mar", "Apr", "May", "Jun",
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ]

    fig, axes = plt.subplots(1, 2, figsize=(15, 6))

    # Year-wise box plot
    sns.boxplot(x="year", y="value", data=df_box, ax=axes[0])
    axes[0].set_title("Year-wise Box Plot (Trend)")
    axes[0].set_xlabel("Year")
    axes[0].set_ylabel("Page Views")

    # Month-wise box plot (FIXED ORDER)
    sns.boxplot(
        x="month_label",
        y="value",
        data=df_box,
        order=order,
        ax=axes[1]
    )
    axes[1].set_title("Month-wise Box Plot (Seasonality)")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Page Views")

    plt.tight_layout()
    fig.savefig("box_plot.png")
    return fig


# ---------------- MAIN TEST RUN ----------------
if __name__ == "__main__":
    draw_line_plot()
    draw_bar_plot()
    draw_box_plot()