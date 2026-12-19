import numpy as np
import matplotlib.pyplot as plt

# Data
electricity_bill = np.array([85, 110, 125, 95, 145, 155, 120, 180, 165, 105,
                             195, 135, 210, 175, 90, 185, 150, 115, 225, 160])
house_size = np.array([60, 75, 80, 65, 95, 100, 85, 120, 110, 70,
                       130, 90, 140, 115, 55, 125, 95, 75, 150, 105])
occupants = np.array([2, 3, 4, 2, 4, 5, 3, 5, 4, 2,
                      6, 3, 6, 5, 2, 5, 4, 3, 7, 4])
ac_usage = np.array([3, 4, 5, 4, 6, 6, 5, 8, 7, 5,
                     8, 6, 9, 7, 3, 8, 6, 4, 10, 7])

y = electricity_bill
X = np.column_stack([np.ones(len(y)), house_size, occupants, ac_usage])
coef = np.linalg.lstsq(X, y, rcond=None)[0]
predict = X @ coef
residual = y - predict
r_squared = 1 - np.sum(residual**2) / np.sum((y - y.mean())**2)
rmse = np.sqrt(np.mean(residual**2))

predictors = [house_size, occupants, ac_usage]
names = ["House size (m²)", "Occupants (people)", "AC usage (hours/day)"]

# Visualization
def vif(j):
    """VIF of variables calculation"""
    others = [p for i, p in enumerate(predictors) if i != j]
    Xo = np.column_stack([np.ones(len(y))] + others)
    b = np.linalg.lstsq(Xo, predictors[j], rcond=None)[0]
    res = predictors[j] - Xo @ b
    r2 = 1 - np.sum(res**2) / np.sum((predictors[j] - predictors[j].mean())**2)
    return 1 / (1 - r2)


vifs = [vif(j) for j in range(3)]

# ---------- Self-check ----------
assert abs(r_squared - 0.9948) < 0.001
assert abs(vifs[0] - 68.9979) < 0.01

# ---------- Style ----------
BLUE, INK, MUTED, GRID = "#257de0", "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({
    "font.size": 10, "text.color": INK, "axes.labelcolor": INK,
    "axes.edgecolor": GRID, "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
    "axes.axisbelow": True,
})

fig, axes = plt.subplots(2, 3, figsize=(15, 9))
fig.suptitle("Which household characteristics explain monthly electricity bills?",
             fontsize=15, fontweight="bold", x=0.01, ha="left")

# Row 1: All predictors vs electricity bill
for ax, x, name in zip(axes[0], predictors, names):
    r = np.corrcoef(x, y)[0, 1]
    slope, intercept = np.polyfit(x, y, 1)       # garis tren sederhana (1 variabel)
    xs = np.linspace(x.min(), x.max(), 50)
    ax.plot(xs, intercept + slope * xs, color=MUTED, lw=1.5, ls="--")
    ax.scatter(x, y, s=45, color=BLUE, edgecolor="white", linewidth=1.5, zorder=3)
    ax.set_title(f"{name}\ncorrelation with bill r = {r:.3f}", loc="left", fontsize=11)
    ax.set_xlabel(name)
    ax.set_ylabel("Electricity bill (USD)")

# Row 2, left side: actual vs predicted
ax = axes[1, 0]
lims = [y.min() - 10, y.max() + 10]
ax.plot(lims, lims, color=MUTED, lw=1.5, ls="--", label="Perfect prediction")
ax.scatter(predict, y, s=45, color=BLUE, edgecolor="white", linewidth=1.5, zorder=3,
           label="Household")
ax.set_xlim(lims); ax.set_ylim(lims)
ax.set_title(f"Model fit: R² = {r_squared*100:.2f}%\nPoints on the line = accurate prediction",
             loc="left", fontsize=11)
ax.set_xlabel("Predicted bill (USD)"); ax.set_ylabel("Actual bill (USD)")
ax.legend(frameon=False, loc="upper left")

# Row 2, mid: residual
ax = axes[1, 1]
ax.axhline(0, color=MUTED, lw=1.5, ls="--")
ax.scatter(predict, residual, s=45, color=BLUE, edgecolor="white", linewidth=1.5, zorder=3)
ax.set_title(f"Prediction errors (RMSE = ${rmse:.2f})\nNo pattern = model is not biased",
             loc="left", fontsize=11)
ax.set_xlabel("Predicted bill (USD)"); ax.set_ylabel("Actual − predicted (USD)")

# Row 2, right side: VIF
ax = axes[1, 2]
short = ["House size", "Occupants", "AC usage"]
bars = ax.barh(short, vifs, color=BLUE, height=0.55)
ax.axvline(10, color=INK, lw=1.2, ls="--")
for bar, v in zip(bars, vifs):
    ax.text(v + 1, bar.get_y() + bar.get_height() / 2, f"{v:.1f}", va="center")
ax.invert_yaxis()
ax.set_xlim(0, max(vifs) * 1.2)
ax.grid(axis="y", visible=False)
ax.set_title("Multicollinearity (VIF)\nAll above 10: predictors overlap strongly",
             loc="left", fontsize=11)
ax.set_xlabel("Variance Inflation Factor (dashed line = 10, common warning level)")

eq = (f"Model: Bill = {coef[0]:.2f} + {coef[1]:.2f}·HouseSize + "
      f"{coef[2]:.2f}·Occupants + {coef[3]:.2f}·ACusage")
fig.text(0.01, 0.01, eq + "   |   n = 20 households (training data only)",
         color=MUTED, fontsize=10)

fig.tight_layout(rect=[0, 0.03, 1, 0.95])
fig.savefig("mlr_visualization.png", dpi=200)
plt.show()
