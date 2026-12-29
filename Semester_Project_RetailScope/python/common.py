from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import PercentFormatter, StrMethodFormatter

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "superstore.xls"
OUT = ROOT / "analysis_output"
CHARTS = OUT / "charts"
TEAL, NAVY, RED = "#127C82", "#172B45", "#A94438"
USD = StrMethodFormatter("${x:,.0f}")
PERCENT = PercentFormatter(xmax=1)
DISCOUNT_EDGES = [0, .1, .2, .3, .4, .5, .6, .7, .8, .9, 1.01]
DISCOUNT_LABELS = [f"{i:02d}-<{i+10}%" for i in range(0, 90, 10)] + ["90-100%"]
DATES = ["order_date", "ship_date", "order_month"]
KEYS = ["row_id", "order_id", "customer_id", "product_id"]
MEASURES = ["sales", "profit", "quantity", "discount"]

pd.set_option("display.float_format", "{:,.2f}".format)
plt.rcParams.update({
    "figure.dpi": 110, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": .22, "font.size": 10,
})


def load_raw():
    """Read the unchanged Orders worksheet."""
    if not DATA.is_file():
        raise FileNotFoundError(f"Superstore workbook not found: {DATA}")
    return pd.read_excel(DATA, sheet_name="Orders")


def discount_bands(rates):
    """Classify valid rates using left-closed decimal boundaries; include 100%."""
    if not rates.between(0, 1).all():
        raise ValueError("Discount rates must be between 0 and 1.")
    return pd.cut(rates, DISCOUNT_EDGES, labels=DISCOUNT_LABELS, right=False)


def validate_orders(lines):
    """Check the required fields and protect the one-row-per-order-line grain."""
    required = KEYS + ["order_date", "ship_date", "ship_mode", "category", "subcategory",
                       "segment", "region", "state", "city"] + MEASURES
    missing_columns = sorted(set(required) - set(lines.columns))
    if missing_columns:
        raise ValueError(f"Required columns are missing: {missing_columns}")
    checks = pd.Series({
        "Missing required values": lines[required].isna().sum().sum(),
        "Duplicate line IDs": lines["row_id"].duplicated().sum(),
        "Ship date before order date": lines["ship_date"].lt(lines["order_date"]).sum(),
        "Sales at or below zero": lines["sales"].le(0).sum(),
        "Invalid quantities": (lines["quantity"].le(0) | lines["quantity"].mod(1).ne(0)).sum(),
        "Discount outside 0–100%": (~lines["discount"].between(0, 1)).sum(),
        "Non-finite numeric values": (~np.isfinite(lines[MEASURES])).sum().sum(),
    }, dtype=int)
    if checks.any():
        raise ValueError(f"Order validation failed:\n{checks[checks.ne(0)].to_string()}")
    return checks


def load_clean():
    """Load the regenerated order lines, with consistent typing and discount bands."""
    path = OUT / "orders_clean.csv"
    if not path.is_file():
        raise FileNotFoundError("Run 01_data_cleaning.ipynb to generate orders_clean.csv.")
    lines = pd.read_csv(path, parse_dates=DATES)
    validate_orders(lines)
    lines["discount_band"] = discount_bands(lines["discount"])
    return lines


def summarize(lines, by):
    """Compute common metrics on order lines with a distinct order count."""
    result = lines.groupby(by, observed=True).agg(
        lines=("row_id", "size"), orders=("order_id", "nunique"), units=("quantity", "sum"),
        sales=("sales", "sum"), profit=("profit", "sum"), loss_lines=("is_loss", "mean"),
    )
    result["margin"] = result["profit"] / result["sales"].replace(0, np.nan)
    return result


def product_identity(lines):
    """Return one record per product ID and flag ambiguous names."""
    grouped = lines.groupby("product_id")["product_name"]
    names = grouped.nunique()
    identity = pd.DataFrame({"product_name": grouped.first(), "observed_names": names})
    identity["name_conflict"] = identity["observed_names"].gt(1)
    identity["product_name"] = identity["product_name"].mask(
        identity["name_conflict"], "Conflicting names - see audit"
    ).fillna("Name missing")
    return identity


def order_totals(lines):
    """Aggregate financial metrics per order and use its longest line ship duration."""
    return lines.groupby("order_id").agg(
        order_date=("order_date", "min"), sales=("sales", "sum"), profit=("profit", "sum"),
        units=("quantity", "sum"), lines=("row_id", "size"), ship_days=("ship_days", "max"),
    )


def ship_by_mode(lines):
    """Measure dispatch time per order and ship mode, rather than per line."""
    return lines.groupby(["order_id", "ship_mode"], as_index=False).agg(
        ship_days=("ship_days", "max"), units=("quantity", "sum"),
        region=("region", "first"), segment=("segment", "first"),
        regions=("region", "nunique"), segments=("segment", "nunique"),
    )


def save_table(table, name, index=True):
    OUT.mkdir(parents=True, exist_ok=True)
    table.to_csv(OUT / (name + ".csv"), index=index)


def finish_chart(figure, name):
    CHARTS.mkdir(parents=True, exist_ok=True)
    figure.savefig(CHARTS / (name + ".png"), dpi=240, bbox_inches="tight", facecolor="white")
    plt.show()
