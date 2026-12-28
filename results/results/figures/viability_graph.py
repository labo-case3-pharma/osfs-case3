import os
import pandas as pd
import matplotlib.pyplot as plt

# (team, condition, live, dead). Our counts are after visual correction
# (automatic: Before 67 live, After 32 live).
rows = [("Northbridge","Before",37,6), ("Northbridge","After",29,29),
        ("Westhaven","Before",52,5), ("Westhaven","After",28,27),
        ("Notre groupe","Before",66,5), ("Notre groupe","After",29,28)]
df = pd.DataFrame(rows, columns=["team","condition","live_count","dead_count"])
df["viability_pct"] = (100*df.live_count/(df.live_count+df.dead_count)).round(2)
os.makedirs("results/figures", exist_ok=True)
df.to_csv("results/viability_summary.csv", index=False)

t = df.pivot(index="team", columns="condition", values="viability_pct")
t = t.loc[["Northbridge","Westhaven","Notre groupe"], ["Before","After"]]
t.columns = ["Avant traitement","Après traitement"]
ax = t.plot.bar(rot=0, figsize=(8,5), color=["#4c72b0","#dd8452"])
for c in ax.containers:
    ax.bar_label(c, fmt="%.1f %%", padding=2)
ax.set(xlabel="", ylabel="Viabilité apparente (%)", ylim=(0,110),
       title="Viabilité apparente avant et après traitement (CASE 3)")
ax.legend(loc="upper center", bbox_to_anchor=(0.5,-0.09), ncol=2, frameon=False)
plt.tight_layout()
plt.savefig("results/figures/viability_comparison.png", dpi=200)
