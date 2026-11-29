"""Bootstrap analysis of API response times."""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parent
DATA_PATH = next(
    (
        path
        for path in (
            ROOT / "data" / "bootstrap" / "tempos_api.csv",
            ROOT / "data" / "tempos_api.csv",
        )
        if path.is_file()
    ),
    ROOT / "data" / "bootstrap" / "tempos_api.csv",
)
OUTPUT_DIR = ROOT / "resultados"
BOOTSTRAP_REPLICATIONS = 10_000
SEED = 1625


def load_times() -> np.ndarray:
    if not DATA_PATH.is_file():
        raise FileNotFoundError(
            f"Arquivo de dados não encontrado: {DATA_PATH}. "
            "Disponibilize os dados em data/bootstrap/tempos_api.csv."
        )

    frame = pd.read_csv(DATA_PATH)
    preferred = ("tempo", "tempo_ms", "tempo_resposta", "tempo_resposta_ms")
    columns = {str(column).strip().lower(): column for column in frame.columns}
    column = next((columns[name] for name in preferred if name in columns), None)
    if column is None:
        numeric_columns = frame.select_dtypes(include="number").columns.tolist()
        if len(numeric_columns) != 1:
            raise ValueError(
                "Informe uma única coluna numérica de tempos ou use um dos "
                f"nomes reconhecidos {preferred}; colunas encontradas: "
                f"{list(frame.columns)}."
            )
        column = numeric_columns[0]

    values = pd.to_numeric(frame[column], errors="coerce").dropna().to_numpy(dtype=float)
    if values.size < 2 or not np.isfinite(values).all():
        raise ValueError("A coluna de tempos deve conter ao menos dois valores finitos.")
    return values


def bootstrap_statistics(values: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(SEED)
    medians = np.empty(BOOTSTRAP_REPLICATIONS)
    means = np.empty(BOOTSTRAP_REPLICATIONS)
    batch_size = max(1, min(BOOTSTRAP_REPLICATIONS, 1_000_000 // values.size))

    for start in range(0, BOOTSTRAP_REPLICATIONS, batch_size):
        stop = min(start + batch_size, BOOTSTRAP_REPLICATIONS)
        samples = rng.choice(values, size=(stop - start, values.size), replace=True)
        medians[start:stop] = np.median(samples, axis=1)
        means[start:stop] = np.mean(samples, axis=1)
    return medians, means


def main() -> None:
    values = load_times()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    mean = float(np.mean(values))
    median = float(np.median(values))
    sd = float(np.std(values, ddof=1))
    q1, q3 = np.percentile(values, [25, 75])
    iqr = float(q3 - q1)
    n = int(values.size)

    bootstrap_medians, bootstrap_means = bootstrap_statistics(values)
    median_ci = np.percentile(bootstrap_medians, [2.5, 97.5]).tolist()
    mean_ci = np.percentile(bootstrap_means, [2.5, 97.5]).tolist()
    mean_se = float(sd / np.sqrt(n))
    parametric_ci = [
        float(mean - 1.96 * mean_se),
        float(mean + 1.96 * mean_se),
    ]

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
    axes[0].hist(values, bins="auto", color="#4472C4", edgecolor="white")
    axes[0].set(title="Distribuição dos tempos de resposta", xlabel="Tempo (ms)", ylabel="Frequência")
    axes[1].boxplot(values, patch_artist=True, boxprops={"facecolor": "#70AD47"})
    axes[1].set(title="Boxplot dos tempos de resposta", ylabel="Tempo (ms)")
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "q1_exploracao.png", dpi=160)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.hist(bootstrap_medians, bins=40, alpha=0.7, label="Medianas bootstrap", color="#4472C4")
    ax.hist(bootstrap_means, bins=40, alpha=0.55, label="Médias bootstrap", color="#ED7D31")
    ax.axvline(median, color="#1F4E79", linestyle="--", label="Mediana observada")
    ax.axvline(mean, color="#C65911", linestyle="--", label="Média observada")
    ax.set(title="Distribuições bootstrap", xlabel="Tempo (ms)", ylabel="Frequência")
    ax.legend()
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "q1_bootstrap.png", dpi=160)
    plt.close(fig)

    result = {
        "n": n,
        "mean": mean,
        "median": median,
        "sd": sd,
        "iqr": iqr,
        "bootstrap_replications": BOOTSTRAP_REPLICATIONS,
        "median_se": float(np.std(bootstrap_medians, ddof=1)),
        "median_ci95": [float(value) for value in median_ci],
        "mean_se": mean_se,
        "mean_bootstrap_ci95": [float(value) for value in mean_ci],
        "mean_parametric_ci95": parametric_ci,
    }
    with (OUTPUT_DIR / "q1_resultados.json").open("w", encoding="utf-8") as output:
        json.dump(result, output, ensure_ascii=False, indent=2, allow_nan=False)
        output.write("\n")

    print(f"Resultados da Q1 salvos em {OUTPUT_DIR.relative_to(ROOT)}/.")


if __name__ == "__main__":
    main()
