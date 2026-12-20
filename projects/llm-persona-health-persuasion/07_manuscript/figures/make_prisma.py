import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = plt.subplots(figsize=(10, 13))
ax.set_xlim(0, 10); ax.set_ylim(0, 13); ax.axis("off")

def box(x, y, w, h, text, fc="#eef4fb", fs=10.5):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08,rounding_size=0.12",
                                fc=fc, ec="#3a5a80", lw=1.2))
    ax.text(x + w/2, y + h/2, text, ha="center", va="center", fontsize=fs, linespacing=1.45)

def arrow(x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="->",
                                 mutation_scale=14, color="#3a5a80", lw=1.2))

ax.text(5, 12.72, "PRISMA 2020 flow diagram (formal-v1, provisional, machine-screened)",
        ha="center", fontsize=13, weight="bold", color="#23405e")
ax.text(5, 12.38, "20 December 2026 — counts pending human calibration, ACM search,\nretrieval of 13 reports, and OpenAlex/DBLP rerun",
        ha="center", fontsize=9.5, color="#555555", linespacing=1.4)

box(0.4, 10.55, 4.4, 1.45,
    "Records identified via databases\nEmbase 188 · Scopus 2,732\nWeb of Science 705 · PsycINFO 18\n(3,643 manual exports)\nACM Digital Library: not searched")
box(5.2, 10.55, 4.4, 1.45,
    "Records identified via other methods\nSupplementary searching /\nbackward citation\n2,864 new records screened", fc="#fdf3e7")

box(2.3, 9.15, 5.4, 1.05,
    "Records screened (title/abstract)\nn = 5,721\n(2,857 formal + 2,864 supplementary)")
arrow(2.6, 10.55, 4.2, 10.22); arrow(7.4, 10.55, 5.8, 10.22)

box(7.85, 9.15, 2.0, 1.05, "Records excluded\nn = 5,632\n(2,796 + 2,836)", fc="#fbeaea", fs=9.5)
arrow(7.7, 9.68, 7.83, 9.68)

box(2.3, 7.75, 5.4, 1.05, "Reports sought for retrieval\nn = 89  (61 formal + 28 supplementary)")
arrow(5, 9.15, 5, 8.82)
box(7.85, 7.75, 2.0, 1.05, "Reports not retrieved\nn = 13", fc="#fbeaea", fs=9.5)
arrow(7.7, 8.28, 7.83, 8.28)

box(2.3, 6.35, 5.4, 1.05, "Reports assessed for eligibility\nn = 76")
arrow(5, 7.75, 5, 7.42)
box(7.85, 5.55, 2.0, 1.85,
    "Reports excluded\nn = 40\nE4 = 24 · E5 = 7\nE2 = 5 · E3 = 2 · E1 = 2", fc="#fbeaea", fs=9.5)
arrow(7.7, 6.88, 7.83, 6.88)

box(2.3, 4.55, 5.4, 1.35,
    "Studies included in review\nn = 36  (health communication: 3)\n102 effect rows extracted", fc="#e8f5e9")
arrow(5, 6.35, 5, 5.92)

box(2.3, 2.95, 5.4, 1.25,
    "Synthesis: narrative (SWiM)\nNo pooled estimate — formal deviation:\n6 Fisher-z-ready effects / 3 studies,\neach in a different stratum; τ² unreliable at k = 3",
    fc="#f3eefb", fs=10)
arrow(5, 4.55, 5, 4.22)

ax.text(5, 2.55, "E1 LLM-as-persuader · E2 no human comparator · E3 different stimuli ·\nE4 no persuasion/experimental-effect outcome · E5 not an empirical primary study",
        ha="center", fontsize=8.5, color="#555555", linespacing=1.4)

plt.tight_layout()
for ext in ("svg", "png", "pdf"):
    fig.savefig(f"prisma-2020-flow.{ext}", dpi=200, bbox_inches="tight")
print("done")
