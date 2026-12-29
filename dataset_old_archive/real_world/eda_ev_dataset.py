
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ==========================================
# 1. LOAD CLEANED DATASET
# ==========================================

file_path = "dataset/real_world/cleaned_ev_charging_stations.csv"
df = pd.read_csv(file_path)

os.makedirs("dataset/real_world/eda_charts", exist_ok=True)

# ==========================================
# 2. DASHBOARD THEME
# ==========================================

sns.set_theme(style="whitegrid")

pink = "#E8A6C8"
lavender = "#B9A7E8"
blue = "#A8C7E8"
purple = "#8872C8"
dark = "#493B55"
background = "#FFF7FB"

# ==========================================
# 3. PREPARE DATA
# ==========================================

states = df["state"].value_counts().head(10)
operators = df["operator"].value_counts().head(10)

ac_dc = pd.Series({
    "AC Points": df["ac_points"].sum(),
    "DC Points": df["dc_points"].sum()
})

power = df["max_power_kw"].dropna()
power = power[power > 0]

total_stations = len(df)
total_states = df["state"].nunique()
total_operators = df["operator"].nunique()
average_power = power.mean()

# ==========================================
# 4. CREATE DASHBOARD
# ==========================================

fig, axes = plt.subplots(2, 2, figsize=(20, 17))

fig.patch.set_facecolor(background)

# ==========================================
# 5. MAIN HEADING
# ==========================================

fig.text(
    0.5, 0.975,
    "INDIA EV CHARGING INFRASTRUCTURE ANALYSIS",
    ha="center",
    fontsize=24,
    fontweight="bold",
    color=dark
)

fig.text(
    0.5, 0.935,
    "REAL-WORLD DATASET  |  EXPLORATORY DATA ANALYSIS",
    ha="center",
    fontsize=13,
    color=purple
)

# ==========================================
# 6. SUMMARY CARDS
# ==========================================

cards = [
    ("TOTAL STATIONS", f"{total_stations:,}", pink),
    ("STATES / UTs", str(total_states), lavender),
    ("OPERATORS", str(total_operators), blue),
    ("AVERAGE POWER", f"{average_power:.1f} kW", "#D9C4E8")
]

positions = [0.13, 0.38, 0.63, 0.88]

for (label, value, color), x in zip(cards, positions):

    fig.text(
        x, 0.855, value,
        ha="center",
        fontsize=21,
        fontweight="bold",
        color=dark,
        bbox=dict(
            boxstyle="round,pad=0.9",
            facecolor=color,
            edgecolor="none"
        )
    )

    fig.text(
        x, 0.795, label,
        ha="center",
        fontsize=11,
        fontweight="bold",
        color=dark
    )

# ==========================================
# 7. CHART 1 - STATE DISTRIBUTION
# ==========================================

ax = axes[0, 0]

bars = ax.barh(
    states.index[::-1],
    states.values[::-1],
    color=sns.color_palette("pastel", 10)
)

ax.set_title(
    "Top 10 States by EV Charging Stations",
    fontsize=15,
    fontweight="bold",
    color=dark,
    pad=18
)

ax.set_xlabel("Number of Stations", labelpad=12)
ax.set_ylabel("State", labelpad=12)

ax.set_xlim(0, states.max() * 1.15)

for bar in bars:
    ax.text(
        bar.get_width() + 30,
        bar.get_y() + bar.get_height() / 2,
        f"{int(bar.get_width()):,}",
        va="center",
        fontsize=10,
        color=dark
    )

# ==========================================
# 8. CHART 2 - OPERATOR DISTRIBUTION
# ==========================================

ax = axes[0, 1]

bars = ax.barh(
    operators.index[::-1],
    operators.values[::-1],
    color=sns.color_palette("pastel", 10)
)

ax.set_title(
    "Top 10 EV Charging Operators",
    fontsize=15,
    fontweight="bold",
    color=dark,
    pad=18
)

ax.set_xlabel("Number of Stations", labelpad=12)
ax.set_ylabel("Operator", labelpad=12)

ax.set_xlim(0, operators.max() * 1.15)

for bar in bars:
    ax.text(
        bar.get_width() + 30,
        bar.get_y() + bar.get_height() / 2,
        f"{int(bar.get_width()):,}",
        va="center",
        fontsize=10,
        color=dark
    )

# ==========================================
# 9. CHART 3 - AC VS DC POINTS
# ==========================================

ax = axes[1, 0]

bars = ax.bar(
    ac_dc.index,
    ac_dc.values,
    color=[pink, lavender],
    width=0.5
)

ax.set_title(
    "AC vs DC Charging Points",
    fontsize=15,
    fontweight="bold",
    color=dark,
    pad=18
)

ax.set_ylabel("Number of Recorded Points", labelpad=12)

ax.set_ylim(0, ac_dc.max() * 1.18)

for bar in bars:
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 250,
        f"{int(bar.get_height()):,}",
        ha="center",
        fontsize=11,
        fontweight="bold",
        color=dark
    )

# ==========================================
# 10. CHART 4 - POWER DISTRIBUTION
# ==========================================

ax = axes[1, 1]

sns.histplot(
    power,
    bins=30,
    color=lavender,
    edgecolor="white",
    ax=ax
)

ax.set_title(
    "EV Charger Power Distribution",
    fontsize=15,
    fontweight="bold",
    color=dark,
    pad=18
)

ax.set_xlabel("Maximum Power (kW)", labelpad=12)
ax.set_ylabel("Number of Stations", labelpad=12)

# ==========================================
# 11. STYLE ALL CHARTS
# ==========================================

for ax in axes.flat:

    ax.set_facecolor("white")

    ax.grid(
        axis="y",
        alpha=0.2
    )

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax.tick_params(
        labelsize=10,
        colors=dark,
        pad=7
    )

# ==========================================
# 12. ADJUST DASHBOARD SPACING
# ==========================================

fig.subplots_adjust(
    left=0.10,
    right=0.96,
    bottom=0.08,
    top=0.70,
    wspace=0.38,
    hspace=0.65
)

# ==========================================
# 13. SAVE DASHBOARD
# ==========================================

output = "dataset/real_world/eda_charts/EV_Analysis_Dashboard.png"

plt.savefig(
    output,
    dpi=300,
    bbox_inches="tight",
    facecolor=background
)

print("\n======================================")
print("EV DASHBOARD CREATED SUCCESSFULLY!")
print("======================================")
print("Total Stations:", total_stations)
print("Total States:", total_states)
print("Total Operators:", total_operators)
print("Average Charger Power:", round(average_power, 2), "kW")
print("\nSaved at:", output)

plt.show()
