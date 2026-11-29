"""Two-sided permutation test comparing algorithm execution times."""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats


ROOT = Path(__file__).resolve().parent
DATA_PATH = next(
    (
        path
        for path in (
            ROOT / "data" / "permutation" / "algoritmos.csv",
            ROOT / "data" / "algoritmos.csv",
        )
        if path.is_file()
    ),
    ROOT / "data" / "permutation" / "algoritmos.csv",
)
OUTPUT_DIR = ROOT / "resultados"
PERMUTATIONS = 10_000
SEED = 1625
ALPHA = 0.05


def load_groups() -> tuple[np.ndarray, np.ndarray]:
    if not DATA_PATH.is_file():
        raise FileNotFoundError(
            f"Arquivo de dados não encontrado: {DATA_PATH}. "
            "Disponibilize os dados em data/permutation/algoritmos.csv."
        )
    frame = pd.read_csv(DATA_PATH)
    required = {"algoritmo"}
    time_column = "tempo_ms" if "tempo_ms" in frame.columns else "tempo"
    required.add(time_column)
    if not required.issubset(frame.columns):
        raise ValueError(
            "O CSV deve conter as colunas 'algoritmo' e 'tempo'; "
            f"colunas encontradas: {list(frame.columns)}."
        )

    frame = frame.loc[:, ["algoritmo", time_column]].copy()
    frame = frame.rename(columns={time_column: "tempo"})
    frame["algoritmo"] = frame["algoritmo"].astype(str).str.strip().str.upper()
    frame["tempo"] = pd.to_numeric(frame["tempo"], errors="coerce")
    frame = frame.dropna(subset=["tempo"])
    unexpected = set(frame["algoritmo"].unique()) - {"A", "B"}
    if unexpected:
        raise ValueError(f"Valores inesperados em 'algoritmo': {sorted(unexpected)}.")
    group_a = frame.loc[frame["algoritmo"] == "A", "tempo"].to_numpy(dtype=float)
    group_b = frame.loc[frame["algoritmo"] == "B", "tempo"].to_numpy(dtype=float)
    if min(group_a.size, group_b.size) < 2:
        raise ValueError("Cada algoritmo deve ter ao menos duas observações válidas.")
    if not np.isfinite(group_a).all() or not np.isfinite(group_b).all():
        raise ValueError("Os tempos devem ser finitos.")
    return group_a, group_b


def main() -> None:
    group_a, group_b = load_groups()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    observed = float(np.median(group_a) - np.median(group_b))

    pooled = np.concatenate((group_a, group_b))
    n_a = group_a.size
    rng = np.random.default_rng(SEED)
    null_statistics = np.empty(PERMUTATIONS)
    for index in range(PERMUTATIONS):
        shuffled = rng.permutation(pooled)
        null_statistics[index] = (
            np.median(shuffled[:n_a]) - np.median(shuffled[n_a:])
        )

    extreme = int(np.count_nonzero(np.abs(null_statistics) >= abs(observed)))
    pvalue = float((extreme + 1) / (PERMUTATIONS + 1))
    welch = stats.ttest_ind(group_a, group_b, equal_var=False)
    variance_a = np.var(group_a, ddof=1)
    variance_b = np.var(group_b, ddof=1)
    welch_df = float(
        (variance_a / group_a.size + variance_b / group_b.size) ** 2
        / (
            (variance_a / group_a.size) ** 2 / (group_a.size - 1)
            + (variance_b / group_b.size) ** 2 / (group_b.size - 1)
        )
    )
    decision = "rejeitar H0" if pvalue < ALPHA else "não rejeitar H0"

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
    axes[0].boxplot([group_a, group_b], tick_labels=["A", "B"], showmeans=True)
    axes[0].set(title="Tempos por algoritmo", xlabel="Algoritmo", ylabel="Tempo (ms)")
    axes[1].hist(group_a, bins="auto", alpha=0.6, density=True, label="A")
    axes[1].hist(group_b, bins="auto", alpha=0.6, density=True, label="B")
    axes[1].set(title="Distribuições dos tempos", xlabel="Tempo (ms)", ylabel="Densidade")
    axes[1].legend()
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "q2_exploracao.png", dpi=160)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.hist(null_statistics, bins=45, color="#A5A5A5", edgecolor="white")
    ax.axvline(observed, color="#C00000", linestyle="--", label="Diferença observada")
    ax.axvline(-observed, color="#C00000", linestyle=":", label="Limite bilateral")
    ax.set(
        title="Distribuição nula: diferença de medianas",
        xlabel="Mediana(A) − mediana(B) (ms)",
        ylabel="Frequência",
    )
    ax.legend()
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "q2_distribuicao_nula.png", dpi=160)
    plt.close(fig)

    result = {
        "n_a": int(group_a.size),
        "n_b": int(group_b.size),
        "statistic_name": "diferença de medianas (A - B)",
        "observed_statistic": observed,
        "permutations": PERMUTATIONS,
        "permutation_pvalue": pvalue,
        "permutation_null_mean": float(np.mean(null_statistics)),
        "welch_t_statistic": float(welch.statistic),
        "welch_df": welch_df,
        "welch_pvalue": float(welch.pvalue),
        "alpha": ALPHA,
        "decision": decision,
        "hypotheses": {
            "null": "As distribuições dos tempos dos algoritmos são iguais.",
            "alternative": "As distribuições dos tempos dos algoritmos diferem.",
        },
    }
    with (OUTPUT_DIR / "q2_resultados.json").open("w", encoding="utf-8") as output:
        json.dump(result, output, ensure_ascii=False, indent=2, allow_nan=False)
        output.write("\n")

    print(f"Resultados da Q2 salvos em {OUTPUT_DIR.relative_to(ROOT)}/.")


if __name__ == "__main__":
    main()
