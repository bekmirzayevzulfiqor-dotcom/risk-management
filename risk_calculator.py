import csv
import numpy as np
import matplotlib.pyplot as plt


def calculate_risk_level(score: int) -> str:
    if score >= 15:
        return "Kritik"
    if score >= 10:
        return "Yuqori"
    if score >= 5:
        return "O'rta"
    return "Past"


def main() -> None:
    risks = []
    with open("risk-register.csv", mode="r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            p = int(row["Ehtimollik"])
            i = int(row["Tasir"])
            score = p * i
            row["Ball"] = score
            row["Daraja"] = calculate_risk_level(score)
            risks.append(row)

    risks.sort(key=lambda x: x["Ball"], reverse=True)

    print("=== RISK REYESTRI TAHLILI ===")
    for r in risks:
        print(
            f"{r['ID']} | Ball: {r['Ball']:2d} ({r['Daraja']:6s}) | "
            f"{r['Risk']} -> [{r['Strategiya']}]"
        )

    matrix = np.array([[p * i for i in range(1, 6)] for p in range(1, 6)])

    fig, ax = plt.subplots(figsize=(7, 6))
    ax.imshow(matrix, cmap="RdYlGn_r", origin="lower", vmin=1, vmax=25)

    cell_labels = {}
    for r in risks:
        key = (int(r["Tasir"]) - 1, int(r["Ehtimollik"]) - 1)
        cell_labels.setdefault(key, []).append(r["ID"])

    for (x, y), ids in cell_labels.items():
        ax.text(
            x,
            y,
            "\n".join(ids),
            ha="center",
            va="center",
            color="black",
            fontweight="bold",
            fontsize=11,
            bbox=dict(boxstyle="round,pad=0.25", facecolor="white", alpha=0.8),
        )

    ax.set_xticks(range(5))
    ax.set_xticklabels([1, 2, 3, 4, 5])
    ax.set_yticks(range(5))
    ax.set_yticklabels([1, 2, 3, 4, 5])
    ax.set_xlabel("Ta'sir (Impact)", fontsize=12)
    ax.set_ylabel("Ehtimollik (Probability)", fontsize=12)
    ax.set_title("Risk matritsasi (Talabalar davomati tizimi)", fontsize=13)

    plt.tight_layout()
    plt.savefig("risk-matrix.png", dpi=150)
    print("\nGrafik saqlandi: risk-matrix.png")


if __name__ == "__main__":
    main()
