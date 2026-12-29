# %% [markdown]
# # SE-408L Introduction to Data Analytics Lab - Complex Engineering Activity (Fall 2026)
# **UET Mardan, Department of Computer Software Engineering**
#
# Pipeline: (0) load + validate + clean -> (1) descriptive stats & histograms -> (2) normality check & area
# -> (3) sampling & hypothesis testing -> (4) correlation -> (5) regression.
#
# Usage: `python ea_analysis.py my_expenses.csv [output_dir]`
# Every number quoted in the report is produced by this file (results saved to `results.json`).

# %%
import sys, json, warnings
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

warnings.filterwarnings("ignore")
RAW = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("my_expenses.csv")
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("outputs")
FIG = OUT / "figures"
FIG.mkdir(parents=True, exist_ok=True)
SEED = 42
R = {}  # results store -> results.json

CATS = ["Transportation", "Academic Supplies", "Refreshments",
        "Social and Extracurricular Activities", "Miscellaneous"]
SHORT = {"Transportation": "Transportation", "Academic Supplies": "Academic Supplies",
         "Refreshments": "Refreshments", "Social and Extracurricular Activities": "Social & Extracurricular",
         "Miscellaneous": "Miscellaneous"}
COL = {"Transportation": "#2a6f97", "Academic Supplies": "#c1666b", "Refreshments": "#d4a017",
       "Social and Extracurricular Activities": "#5b8e7d", "Miscellaneous": "#7b6d8d"}
plt.rcParams.update({"figure.dpi": 130, "savefig.dpi": 200, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.grid": True, "grid.alpha": .25,
                     "font.size": 9, "axes.titlesize": 10, "axes.titleweight": "bold"})

def save(fig, name):
    fig.tight_layout()
    fig.savefig(FIG / name, bbox_inches="tight")
    plt.close(fig)

# %% [markdown]
# ## 0. Load, validate and clean the data

# %%
raw = pd.read_csv(RAW, encoding="utf-8-sig")
log = {"rows_raw": len(raw)}
df = raw.copy()

# 0.1 tidy text fields
for c in ["id", "category", "expense_type", "location", "notes", "trip_purpose", "mode", "record_source"]:
    df[c] = df[c].astype("string").str.strip()
# 0.2 types
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["amount_pkr"] = pd.to_numeric(df["amount_pkr"], errors="coerce")
df["commute_minutes"] = pd.to_numeric(df["commute_minutes"], errors="coerce")
# 0.3 validation checks (each is recorded in the log)
log["null_core_fields"] = int(df[["id", "date", "time", "category", "expense_type", "amount_pkr"]].isna().sum().sum())
log["duplicate_ids"] = int(df["id"].duplicated().sum())
log["duplicate_rows_ignoring_id"] = int(df.drop(columns="id").duplicated().sum())
log["non_positive_amounts"] = int((df["amount_pkr"] <= 0).sum())
log["bad_dates"] = int(df["date"].isna().sum())
log["bad_times"] = int((~df["time"].str.match(r"^([01]\d|2[0-3]):[0-5]\d$")).sum())
log["unknown_categories"] = int((~df["category"].isin(CATS)).sum())
log["commute_minutes_outside_5_120"] = int(((df["commute_minutes"] < 5) | (df["commute_minutes"] > 120)).sum())
# 0.4 drop true duplicates / invalid rows (none expected - logged anyway)
before = len(df)
df = df.drop_duplicates(subset=[c for c in df.columns if c != "id"])
df = df[(df.amount_pkr > 0) & df.date.notna() & df.category.isin(CATS)]
log["rows_removed"] = before - len(df)
log["rows_clean"] = len(df)
# 0.5 derived fields
df["year"] = df.date.dt.year
df["month"] = df.date.dt.to_period("M").astype(str)
df["weekday"] = df.date.dt.day_name()
df["hour"] = df["time"].str[:2].astype(int)
df["is_one_off"] = df.expense_type.isin(["Laptop", "Semester fee"])   # flagged, NOT deleted
df["log_amount"] = np.log(df.amount_pkr)
df["data_basis"] = "Self-estimated"
df = df.sort_values(["date", "time", "id"]).reset_index(drop=True)
# 0.6 coverage
cal = pd.date_range(df.date.min(), df.date.max())
miss = cal.difference(df.date.unique())
log.update(date_min=str(df.date.min().date()), date_max=str(df.date.max().date()),
           calendar_days=len(cal), days_recorded=int(df.date.nunique()),
           missing_weekdays=int((miss.dayofweek < 5).sum()), missing_weekend_days=int((miss.dayofweek >= 5).sum()),
           record_source_values=df.record_source.value_counts().to_dict(),
           one_off_rows=int(df.is_one_off.sum()))
# 0.7 derived tables
daily = (df.groupby("date").agg(total_pkr=("amount_pkr", "sum"), n_records=("id", "count")).reset_index())
routine = df[~df.is_one_off].groupby("date").amount_pkr.sum().rename("routine_total_pkr")
daily = daily.merge(routine, on="date", how="left").fillna({"routine_total_pkr": 0})
daily["has_one_off"] = daily.total_pkr != daily.routine_total_pkr
inb = df[df.trip_purpose == "To university"][["date", "amount_pkr", "commute_minutes"]].rename(
    columns={"amount_pkr": "inbound_fare"})
ret = df[df.trip_purpose == "Return home"][["date", "amount_pkr"]].rename(columns={"amount_pkr": "return_fare"})
trips = inb.merge(ret, on="date", how="left")
trips["roundtrip_fare"] = trips.inbound_fare + trips.return_fare
trips["year"] = trips.date.dt.year
log["commute_trips"] = len(trips)
log["commute_trips_with_return"] = int(trips.return_fare.notna().sum())
log["return_equals_inbound_pct"] = round(float((trips.inbound_fare == trips.return_fare).mean() * 100), 1)
R["cleaning"] = log
df.drop(columns=["month"]).to_csv(OUT / "expenses_clean.csv", index=False)
daily.to_csv(OUT / "daily_totals.csv", index=False)
trips.to_csv(OUT / "commute_trips.csv", index=False)

# overview numbers + figures
tot = df.groupby("category").amount_pkr.agg(["count", "sum"])
tot["share_pct"] = tot["sum"] / tot["sum"].sum() * 100
R["overview"] = {"total_pkr": float(df.amount_pkr.sum()),
                 "by_category": {k: {"count": int(v["count"]), "sum": float(v["sum"]), "share_pct": float(v["share_pct"])}
                                 for k, v in tot.iterrows()},
                 "by_year": {int(k): float(v) for k, v in df.groupby("year").amount_pkr.sum().items()},
                 "one_off_total": float(df[df.is_one_off].amount_pkr.sum()),
                 "expense_types": df.expense_type.value_counts().to_dict()}

fig, ax = plt.subplots(1, 2, figsize=(9, 3.4), gridspec_kw={"width_ratios": [1, 1.5]})
t2 = tot.loc[CATS]
ax[0].barh([SHORT[c] for c in CATS][::-1], t2["sum"][::-1] / 1000, color=[COL[c] for c in CATS][::-1])
for i, v in enumerate(t2["sum"][::-1] / 1000):
    ax[0].text(v + 5, i, f"{v:,.0f}k", va="center", fontsize=8)
ax[0].set_xlabel("Total spend (PKR thousand)"); ax[0].set_title("Where the money went"); ax[0].grid(axis="y", visible=False)
ax[0].set_xlim(0, t2["sum"].max() / 1000 * 1.18)
m = df.groupby(["month", df.is_one_off]).amount_pkr.sum().unstack(fill_value=0)
m = m.reindex(columns=[False, True], fill_value=0)
x = np.arange(len(m))
ax[1].bar(x, m[False] / 1000, color="#2a6f97", label="Routine spending")
ax[1].bar(x, m[True] / 1000, bottom=m[False] / 1000, color="#c1666b", label="Semester fee / laptop")
ax[1].set_xticks(x[::4]); ax[1].set_xticklabels([s for s in m.index[::4]], rotation=45, ha="right", fontsize=7)
ax[1].set_ylabel("PKR thousand"); ax[1].set_title("Monthly spending"); ax[1].legend(frameon=False, fontsize=8)
save(fig, "fig0_overview.png")


# 0.8 spending by year/category and weekday pattern (extra descriptive views)
yc = df.pivot_table(index="year", columns="category", values="amount_pkr", aggfunc="sum", fill_value=0)[CATS]
R["overview"]["by_year_category"] = {int(y): {c: float(v) for c, v in row.items()} for y, row in yc.iterrows()}
wd_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
dd = daily.assign(weekday=daily.date.dt.day_name())
wd_tab = dd.groupby("weekday").agg(days=("date", "count"), mean_routine=("routine_total_pkr", "mean")).reindex(wd_order)
R["overview"]["weekday"] = {k: {"days": int(v.days), "mean_routine": float(v.mean_routine)} for k, v in wd_tab.iterrows()}
fig, ax = plt.subplots(figsize=(5.6, 3.4))
bottom = np.zeros(len(yc))
for c in CATS:
    ax.bar(yc.index.astype(str), yc[c] / 1000, bottom=bottom, color=COL[c], label=SHORT[c]); bottom += yc[c].values / 1000
ax.set_ylabel("Spend (PKR thousand)"); ax.set_title("Spending by year and category"); ax.legend(frameon=False, fontsize=7.5)
ax.set_xlabel("Year (2023 starts in September, 2026 ends 7 December)")
save(fig, "fig5_year_category.png")
fig, ax = plt.subplots(figsize=(5.6, 3.2))
ax.bar([w[:3] for w in wd_order], wd_tab.mean_routine, color="#2a6f97")
for i, v in enumerate(wd_tab.mean_routine): ax.text(i, v + 15, f"{v:,.0f}", ha="center", fontsize=8)
ax.set_ylabel("Average routine spend per recorded day (PKR)"); ax.set_title("Routine spending by weekday"); ax.grid(axis="x", visible=False)
save(fig, "fig6_weekday.png")

# %% [markdown]
# ## Q1. Descriptive statistics and histograms

# %%
def describe(s):
    return {"n": int(len(s)), "mean": float(s.mean()), "std": float(s.std(ddof=1)), "min": float(s.min()),
            "median": float(s.median()), "max": float(s.max()), "skew": float(stats.skew(s)),
            "kurtosis": float(stats.kurtosis(s)), "cv_pct": float(s.std(ddof=1) / s.mean() * 100)}

q1 = {c: describe(df[df.category == c].amount_pkr) for c in CATS}
q1_ex = {c: describe(df[(df.category == c) & ~df.is_one_off].amount_pkr) for c in CATS}
q1["Overall (all records)"] = describe(df.amount_pkr)
R["q1"] = {"all": q1, "excluding_one_offs": q1_ex}
R["q1"]["transport_by_mode"] = {m_: describe(df[(df.category == "Transportation") & (df["mode"] == m_)].amount_pkr)
                                for m_ in ["Motorcycle", "Rickshaw"]}
R["q1"]["academic_by_type"] = {k: {"count": int(v["count"]), "mean": float(v["mean"]), "min": float(v["min"]), "max": float(v["max"])}
                               for k, v in df[df.category == "Academic Supplies"].groupby("expense_type").amount_pkr.agg(
                                   ["count", "mean", "min", "max"]).iterrows()}
pd.DataFrame(q1).T.round(2).to_csv(OUT / "q1_descriptive_stats.csv")

panels = [(c, df[df.category == c].amount_pkr, "") for c in CATS]
panels.insert(2, ("Academic Supplies", df[(df.category == "Academic Supplies") & ~df.is_one_off].amount_pkr,
                  " (excl. laptop & semester fees)"))
fig, axs = plt.subplots(2, 3, figsize=(11, 6))
for ax, (c, s, sub) in zip(axs.ravel(), panels):
    bins = min(40, max(10, int(np.sqrt(len(s)) * 1.6)))
    ax.hist(s, bins=bins, color=COL[c], alpha=.85, edgecolor="white", linewidth=.4)
    ax.axvline(s.mean(), color="black", lw=1.4, ls="--", label=f"mean {s.mean():,.0f}")
    ax.axvline(s.median(), color="#c1121f", lw=1.4, label=f"median {s.median():,.0f}")
    ax.set_title(f"{SHORT[c]}{sub}\nn={len(s)}, skew={stats.skew(s):.2f}", fontsize=9)
    ax.set_xlabel("Amount (PKR)"); ax.set_ylabel("Frequency"); ax.legend(frameon=False, fontsize=7.5)
save(fig, "fig1_histograms.png")

fig, axs = plt.subplots(1, 5, figsize=(13, 2.8))
for ax, c in zip(axs, CATS):
    s = df[df.category == c].log_amount
    ax.hist(s, bins=min(30, max(8, int(np.sqrt(len(s)) * 1.5))), color=COL[c], alpha=.85, edgecolor="white", linewidth=.4)
    ax.set_title(f"{SHORT[c]}\nskew(log)={stats.skew(s):.2f}", fontsize=8.5); ax.set_xlabel("ln(amount)")
axs[0].set_ylabel("Frequency")
save(fig, "fig1b_log_histograms.png")

# %% [markdown]
# ## Q2. Normality check and area between minimum and maximum

# %%
def normality(s):
    s = np.asarray(s, float)
    sh = stats.shapiro(s)
    dag = stats.normaltest(s)
    ks = stats.kstest((s - s.mean()) / s.std(ddof=1), "norm")  # note: parameters estimated -> indicative only
    return {"shapiro_W": float(sh.statistic), "shapiro_p": float(sh.pvalue), "dagostino_p": float(dag.pvalue),
            "ks_p": float(ks.pvalue), "skew": float(stats.skew(s)), "excess_kurtosis": float(stats.kurtosis(s))}

def area_min_max(s):
    mu, sd = np.mean(s), np.std(s, ddof=1)
    return float((stats.norm.cdf((np.max(s) - mu) / sd) - stats.norm.cdf((np.min(s) - mu) / sd)) * 100)

def sigma_coverage(s):
    mu, sd = np.mean(s), np.std(s, ddof=1)
    return {f"{k}sd": float(np.mean(np.abs(s - mu) <= k * sd) * 100) for k in (1, 2, 3)}

groups = {SHORT[c]: df[df.category == c].amount_pkr.values for c in CATS}
groups["Transportation (motorcycle only)"] = df[(df.category == "Transportation") & (df["mode"] == "Motorcycle")].amount_pkr.values
groups["Academic (excl. one-offs)"] = df[(df.category == "Academic Supplies") & ~df.is_one_off].amount_pkr.values
q2 = {}
for g, s in groups.items():
    q2[g] = {"n": len(s), "mean": float(np.mean(s)), "std": float(np.std(s, ddof=1)), "min": float(np.min(s)), "max": float(np.max(s)),
             "z_min": float((np.min(s) - np.mean(s)) / np.std(s, ddof=1)), "z_max": float((np.max(s) - np.mean(s)) / np.std(s, ddof=1)),
             "area_min_max_pct": area_min_max(s), "empirical_coverage": sigma_coverage(s), **normality(s)}
    ls = np.log(s)
    q2[g]["log"] = {"area_min_max_pct": area_min_max(ls), **normality(ls)}
R["q2"] = q2
rows = [{"group": g, "n": v["n"], "area_pct_raw": v["area_min_max_pct"], "shapiro_p_raw": v["shapiro_p"], "skew_raw": v["skew"],
         "area_pct_log": v["log"]["area_min_max_pct"], "shapiro_p_log": v["log"]["shapiro_p"], "skew_log": v["log"]["skew"]}
        for g, v in q2.items()]
pd.DataFrame(rows).round(4).to_csv(OUT / "q2_normality_table.csv", index=False)

# candidates that look bell shaped on screen: Refreshments (raw), Motorcycle fares (raw), Social (log)
fig, axs = plt.subplots(2, 3, figsize=(11, 6))
cand = [("Refreshments", groups["Refreshments"], False, COL["Refreshments"]),
        ("Transportation (motorcycle only)", groups["Transportation (motorcycle only)"], False, COL["Transportation"]),
        ("Social & Extracurricular", groups["Social & Extracurricular"], True, COL["Social and Extracurricular Activities"])]
for i, (g, s, use_log, colr) in enumerate(cand):
    v = np.log(s) if use_log else s
    mu, sd = v.mean(), v.std(ddof=1)
    ax = axs[0, i]
    ax.hist(v, bins=min(28, int(np.sqrt(len(v)) * 1.6) + 4), density=True, color=colr, alpha=.8, edgecolor="white", linewidth=.4)
    xs = np.linspace(min(v.min(), mu - 3.3 * sd), max(v.max(), mu + 3.3 * sd), 300)
    ax.plot(xs, stats.norm.pdf(xs, mu, sd), color="black", lw=1.5, label="fitted normal")
    xm = np.linspace(v.min(), v.max(), 200)
    ax.fill_between(xm, stats.norm.pdf(xm, mu, sd), color="grey", alpha=.18, label=f"area min-max = {area_min_max(v):.2f}%")
    ax.set_title(f"{g}{' (log scale)' if use_log else ''}", fontsize=9); ax.legend(frameon=False, fontsize=7.5, loc="upper left")
    ax.set_xlabel("ln(PKR)" if use_log else "PKR")
    ax2 = axs[1, i]
    (osm, osr), (slope, intercept, r) = stats.probplot(v, dist="norm")
    ax2.scatter(osm, osr, s=6, color=colr, alpha=.6); ax2.plot(osm, slope * osm + intercept, color="black", lw=1.2)
    p = stats.shapiro(v).pvalue
    ax2.set_title(f"Q-Q plot, Shapiro p = {p:.2g}", fontsize=9); ax2.set_xlabel("Theoretical quantiles"); ax2.set_ylabel("Sample quantiles")
save(fig, "fig2_normality.png")

# %% [markdown]
# ## Q3. Sampling and hypothesis testing (population = daily total expense)

# %%
rng = np.random.default_rng(SEED)
def q3_run(pop, label):
    pop = np.asarray(pop, float)
    mu, sigma = pop.mean(), pop.std(ddof=0)       # population parameters (the dataset IS the population)
    res = {"N": len(pop), "mu": float(mu), "sigma": float(sigma), "skew": float(stats.skew(pop)), "samples": []}
    idx_pool = np.arange(len(pop))
    for k in range(1, 4):
        idx = rng.choice(idx_pool, size=3, replace=False)
        x = pop[idx]
        xbar, s = x.mean(), x.std(ddof=1)
        t, p_t = stats.ttest_1samp(x, mu)
        z = (xbar - mu) / (sigma / np.sqrt(3))
        p_z = 2 * (1 - stats.norm.cdf(abs(z)))
        tcrit = stats.t.ppf(.975, 2)
        res["samples"].append({"id": k, "values": [float(v) for v in x], "mean": float(xbar), "sd": float(s),
                               "diff": float(xbar - mu), "t": float(t), "p_t": float(p_t), "z": float(z), "p_z": float(p_z),
                               "ci95": [float(xbar - tcrit * s / np.sqrt(3)), float(xbar + tcrit * s / np.sqrt(3))]})
    means = np.array([s_["mean"] for s_ in res["samples"]])
    t3, p3 = stats.ttest_1samp(means, mu)
    allx = np.concatenate([s_["values"] for s_ in res["samples"]])
    t9, p9 = stats.ttest_1samp(allx, mu)
    res["three_means"] = {"mean_of_means": float(means.mean()), "t": float(t3), "p": float(p3)}
    res["pooled9"] = {"mean": float(allx.mean()), "t": float(t9), "p": float(p9), "df": 8}
    # sampling distribution of x-bar for n=3 (5000 repeats)
    sim = np.array([pop[rng.choice(idx_pool, 3, replace=False)].mean() for _ in range(5000)])
    se = sigma / np.sqrt(3) * np.sqrt((len(pop) - 3) / (len(pop) - 1))
    res["simulation"] = {"mean_of_sample_means": float(sim.mean()), "sd_of_sample_means": float(sim.std(ddof=1)),
                         "theoretical_se": float(se), "pct_outside_2se": float(np.mean(np.abs(sim - mu) > 1.96 * se) * 100),
                         "pct_within_10pct_of_mu": float(np.mean(np.abs(sim - mu) <= .10 * mu) * 100),
                         "skew_of_sample_means": float(stats.skew(sim))}
    res["_sim"] = sim
    return res

popA = daily.total_pkr.values
popB = daily.loc[~daily.has_one_off, "total_pkr"].values
q3A, q3B = q3_run(popA, "all days"), q3_run(popB, "routine days")
R["q3"] = {"all_days": {k: v for k, v in q3A.items() if k != "_sim"},
           "excl_one_off_days": {k: v for k, v in q3B.items() if k != "_sim"}, "seed": SEED}
fig, axs = plt.subplots(2, 2, figsize=(10, 6))
for j, (q, ttl, pop) in enumerate([(q3A, "All 792 days", popA), (q3B, "784 routine days (8 one-off days excluded)", popB)]):
    ax = axs[0, j]
    ax.hist(pop, bins=np.logspace(np.log10(pop.min()), np.log10(pop.max()), 45), color="#2a6f97", alpha=.85, edgecolor="white", linewidth=.3)
    ax.axvline(q["mu"], color="black", ls="--", lw=1.4, label=f"population mean = {q['mu']:,.0f}")
    for s_, c_ in zip(q["samples"], ["#c1121f", "#d4a017", "#5b8e7d"]):
        ax.axvline(s_["mean"], color=c_, lw=1.4, label=f"sample {s_['id']} mean = {s_['mean']:,.0f}")
    ax.set_xscale("log"); ax.set_title(f"Daily total - {ttl}", fontsize=9)
    ax.set_xlabel("Daily total (PKR, log axis)"); ax.set_ylabel("Days"); ax.legend(frameon=False, fontsize=7)
    ax = axs[1, j]
    sim = q["_sim"]
    ax.hist(sim, bins=60, color="#7b6d8d", alpha=.85, edgecolor="white", linewidth=.3)
    ax.axvline(q["mu"], color="black", ls="--", lw=1.4)
    ax.set_title(f"Sampling distribution of x-bar (n=3, 5000 draws), skew={stats.skew(sim):.1f}", fontsize=9)
    ax.set_xlabel("Sample mean (PKR)"); ax.set_ylabel("Frequency")
save(fig, "fig3_sampling.png")
pd.DataFrame([{"population": lab, "sample": s_["id"], "values": s_["values"], "mean": s_["mean"], "pop_mean": q["mu"],
               "t": s_["t"], "p_t": s_["p_t"], "z": s_["z"], "p_z": s_["p_z"]}
              for lab, q in [("all days", q3A), ("routine days", q3B)] for s_ in q["samples"]]).round(4).to_csv(OUT / "q3_samples.csv", index=False)

# %% [markdown]
# ## Q4. Correlation: commute time vs. conveyance cost (509 inbound trips)

# %%
x, y = trips.commute_minutes.values, trips.inbound_fare.values
r, p = stats.pearsonr(x, y)
rho, p_rho = stats.spearmanr(x, y)
tau, p_tau = stats.kendalltau(x, y)
n = len(x); z_ = np.arctanh(r); se_ = 1 / np.sqrt(n - 3)
ci = [float(np.tanh(z_ - 1.96 * se_)), float(np.tanh(z_ + 1.96 * se_))]
r_rt, p_rt = stats.pearsonr(x, trips.roundtrip_fare)
by_year = {int(yy): {"n": int(len(g)), "r": float(stats.pearsonr(g.commute_minutes, g.inbound_fare)[0]),
                     "mean_fare": float(g.inbound_fare.mean()), "mean_min": float(g.commute_minutes.mean())}
           for yy, g in trips.groupby("year")}
bands = pd.cut(trips.commute_minutes, [0, 20, 30, 40, 60], labels=["<=20", "21-30", "31-40", ">40"])
band_tab = trips.groupby(bands).agg(trips=("inbound_fare", "size"), mean_fare=("inbound_fare", "mean"),
                                    mean_min=("commute_minutes", "mean"), sd_fare=("inbound_fare", "std"))
band_tab["fare_per_min"] = band_tab.mean_fare / band_tab.mean_min
wd = df[df.trip_purpose == "To university"].groupby("weekday").agg(minutes=("commute_minutes", "mean"), fare=("amount_pkr", "mean"))
R["q4"] = {"n": n, "pearson_r": float(r), "p": float(p), "r2": float(r ** 2), "ci95": ci, "spearman": float(rho), "spearman_p": float(p_rho),
           "kendall": float(tau), "r_roundtrip": float(r_rt), "by_year": by_year,
           "time_desc": describe(trips.commute_minutes), "fare_desc": describe(trips.inbound_fare),
           "bands": {str(k): {c: float(v) for c, v in row.items()} for k, row in band_tab.iterrows()},
           "weekday": {k: {c: float(v) for c, v in row.items()} for k, row in wd.iterrows()},
           "return_vs_inbound_equal_pct": log["return_equals_inbound_pct"],
           "rickshaw": {"trips": int((df["mode"] == "Rickshaw").sum()), "mean": float(df[df["mode"] == "Rickshaw"].amount_pkr.mean()),
                        "total": float(df[df["mode"] == "Rickshaw"].amount_pkr.sum()),
                        "share_of_transport_pct": float(df[df["mode"] == "Rickshaw"].amount_pkr.sum() / df[df.category == "Transportation"].amount_pkr.sum() * 100),
                        "share_of_transport_trips_pct": float((df["mode"] == "Rickshaw").sum() / (df.category == "Transportation").sum() * 100)},
           "motorcycle_mean": float(df[df["mode"] == "Motorcycle"].amount_pkr.mean())}

fig, ax = plt.subplots(figsize=(5.6, 3.6))
ax.scatter(x + np.random.default_rng(1).normal(0, .12, n), y, s=12, alpha=.4, color="#2a6f97")
ax.set_xlabel("Commute time to university (minutes)"); ax.set_ylabel("One-way fare (PKR)")
ax.set_title(f"Commute time vs fare (r = {r:.2f}, n = {n})")
save(fig, "fig4a_scatter.png")

# %% [markdown]
# ## Q5. Regression: cost = b0 + b1 * time

# %%
lr = stats.linregress(x, y)
b1, b0 = lr.slope, lr.intercept
yhat = b0 + b1 * x
resid = y - yhat
sse = float(np.sum(resid ** 2)); sst = float(np.sum((y - y.mean()) ** 2))
s_e = float(np.sqrt(sse / (n - 2)))
t_b0 = b0 / lr.intercept_stderr
tcrit = stats.t.ppf(.975, n - 2)
F = (sst - sse) / (sse / (n - 2))
xm_ = np.linspace(x.min(), x.max(), 200)
sxx = float(np.sum((x - x.mean()) ** 2))
se_mean = s_e * np.sqrt(1 / n + (xm_ - x.mean()) ** 2 / sxx)
se_pred = s_e * np.sqrt(1 + 1 / n + (xm_ - x.mean()) ** 2 / sxx)
# heteroscedasticity check (Spearman |resid| vs fitted) and residual normality
het_rho, het_p = stats.spearmanr(np.abs(resid), yhat)
sh_res = stats.shapiro(resid)
# year effect: add year dummies via least squares to test whether inflation confounds the slope
yrs = sorted(trips.year.unique())
X2 = np.column_stack([np.ones(n), x] + [(trips.year.values == yy).astype(float) for yy in yrs[1:]])
beta2 = np.linalg.lstsq(X2, y, rcond=None)[0]
r2_year = 1 - np.sum((y - X2 @ beta2) ** 2) / sst
# optimisation insights
def fare(m): return b0 + b1 * m
extra10 = b1 * 10
over40 = trips[trips.commute_minutes > 40]
saving_if_capped = float(np.sum(np.maximum(over40.commute_minutes - 40, 0) * b1))
saving_if_10pct = float(np.sum(b1 * trips.commute_minutes * .10))
R["q5"] = {"slope": float(b1), "intercept": float(b0), "slope_se": float(lr.stderr), "intercept_se": float(lr.intercept_stderr),
           "slope_ci95": [float(b1 - tcrit * lr.stderr), float(b1 + tcrit * lr.stderr)],
           "intercept_ci95": [float(b0 - tcrit * lr.intercept_stderr), float(b0 + tcrit * lr.intercept_stderr)],
           "t_slope": float(b1 / lr.stderr), "t_intercept": float(t_b0), "p_slope": float(lr.pvalue),
           "r2": float(lr.rvalue ** 2), "adj_r2": float(1 - (1 - lr.rvalue ** 2) * (n - 1) / (n - 2)), "F": float(F), "std_error_est": s_e,
           "rmse": float(np.sqrt(sse / n)), "mae": float(np.mean(np.abs(resid))),
           "resid_shapiro_p": float(sh_res.pvalue), "resid_skew": float(stats.skew(resid)), "het_rho": float(het_rho), "het_p": float(het_p),
           "r2_with_year_dummies": float(r2_year),
           "pred": {str(m): float(fare(m)) for m in (15, 20, 30, 40, 50)},
           "extra_10min_pkr": float(extra10), "min_time": float(x.min()), "max_time": float(x.max()),
           "trips_over_40": int(len(over40)), "saving_cap40_pkr": saving_if_capped, "saving_10pct_pkr": saving_if_10pct,
           "total_inbound_fare": float(y.sum()),
           "fare_share_variance_explained_pct": float(lr.rvalue ** 2 * 100)}
fig, axs = plt.subplots(1, 3, figsize=(13, 4))
ax = axs[0]
jit = np.random.default_rng(1).normal(0, .12, n)
ax.scatter(x + jit, y, s=12, alpha=.35, color="#2a6f97", label="trips (n=509, jittered)")
ax.fill_between(xm_, b0 + b1 * xm_ - tcrit * se_pred, b0 + b1 * xm_ + tcrit * se_pred, color="grey", alpha=.15, label="95% prediction band")
ax.fill_between(xm_, b0 + b1 * xm_ - tcrit * se_mean, b0 + b1 * xm_ + tcrit * se_mean, color="#c1121f", alpha=.3, label="95% CI of line")
ax.plot(xm_, b0 + b1 * xm_, color="#c1121f", lw=2, label=f"y = {b0:.1f} + {b1:.3f}x  (R²={lr.rvalue**2:.2f})")
ax.set_xlabel("Commute time to university (minutes)"); ax.set_ylabel("One-way fare (PKR)")
ax.set_title("Regression of fare on commute time"); ax.legend(frameon=False, fontsize=7.5)
ax = axs[1]
ax.scatter(yhat, resid, s=10, alpha=.35, color="#7b6d8d"); ax.axhline(0, color="black", lw=1)
ax.set_xlabel("Fitted fare (PKR)"); ax.set_ylabel("Residual (PKR)"); ax.set_title("Residuals vs fitted")
ax = axs[2]
bt = band_tab.reset_index()
bars = ax.bar(bt.iloc[:, 0].astype(str), bt.mean_fare, color=["#9bc1d9", "#6fa3c3", "#3f7fa8", "#2a6f97"])
for b_, (tr, mf) in zip(bars, zip(bt.trips, bt.mean_fare)):
    ax.text(b_.get_x() + b_.get_width() / 2, mf + 1, f"{mf:.0f} PKR\n(n={tr})", ha="center", fontsize=8)
ax.set_ylim(0, bt.mean_fare.max() * 1.25); ax.set_xlabel("Commute time band (min)"); ax.set_ylabel("Mean one-way fare (PKR)")
ax.set_title("Mean fare by time band"); ax.grid(axis="x", visible=False)
save(fig, "fig4_regression.png")

fig, ax = plt.subplots(figsize=(5.2, 3.6))
ax.hist(x, bins=range(10, 56, 2), color="#2a6f97", alpha=.85, edgecolor="white")
ax.set_xlabel("Commute time (min)"); ax.set_ylabel("Trips"); ax.set_title("Distribution of commute time")
save(fig, "fig4b_commute_hist.png")

# %%
def default(o):
    if isinstance(o, (np.integer,)): return int(o)
    if isinstance(o, (np.floating,)): return float(o)
    if isinstance(o, (np.bool_,)): return bool(o)
    return str(o)
json.dump(R, open(OUT / "results.json", "w"), indent=2, default=default)
print("Pipeline complete. Outputs in", OUT.resolve())
