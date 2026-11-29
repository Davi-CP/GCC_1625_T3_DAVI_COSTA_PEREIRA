"""Simple and multiple linear regression analysis of property prices."""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.stats.diagnostic import het_breuschpagan
from statsmodels.stats.outliers_influence import variance_inflation_factor


ROOT = Path(__file__).resolve().parent
DATA_PATH = next(
    (
        path
        for path in (
            ROOT / "data" / "regressao" / "imoveis.csv",
            ROOT / "data" / "imoveis.csv",
        )
        if path.is_file()
    ),
    ROOT / "data" / "regressao" / "imoveis.csv",
)
OUTPUT_DIR = ROOT / "resultados"
MULTIPLE_PREDICTORS = [
    "area",
    "quartos",
    "banheiros",
    "idade",
    "distancia_centro",
]
REQUIRED_COLUMNS = ["preco", *MULTIPLE_PREDICTORS]


def finite_number(value: object) -> float | None:
    number = float(value)
    return number if np.isfinite(number) else None


def model_results(model: sm.regression.linear_model.RegressionResultsWrapper) -> dict:
    return {
        "n": int(model.nobs),
        "coefficients": {name: finite_number(value) for name, value in model.params.items()},
        "standard_errors": {
            name: finite_number(value) for name, value in model.bse.items()
        },
        "test_statistics": {name: finite_number(value) for name, value in model.tvalues.items()},
        "p_values": {name: finite_number(value) for name, value in model.pvalues.items()},
        "r_squared": finite_number(model.rsquared),
        "adjusted_r_squared": finite_number(model.rsquared_adj),
        "regression_standard_error": finite_number(np.sqrt(model.mse_resid)),
        "f_statistic": finite_number(model.fvalue),
        "f_pvalue": finite_number(model.f_pvalue),
        "residual_degrees_of_freedom": finite_number(model.df_resid),
    }


def diagnostics(
    model: sm.regression.linear_model.RegressionResultsWrapper, predictors: pd.DataFrame
) -> dict:
    influence = model.get_influence()
    studentized = influence.resid_studentized_internal
    bp_lm, bp_lm_pvalue, bp_f, bp_f_pvalue = het_breuschpagan(
        model.resid, model.model.exog
    )
    return {
        "breusch_pagan_lm": finite_number(bp_lm),
        "breusch_pagan_lm_pvalue": finite_number(bp_lm_pvalue),
        "breusch_pagan_f": finite_number(bp_f),
        "breusch_pagan_f_pvalue": finite_number(bp_f_pvalue),
        "studentized_residuals_abs_max": finite_number(np.max(np.abs(studentized))),
        "observations_abs_studentized_residual_over_3": int(
            np.count_nonzero(np.abs(studentized) > 3)
        ),
        "predictors": list(predictors.columns),
    }


def load_data() -> pd.DataFrame:
    if not DATA_PATH.is_file():
        raise FileNotFoundError(
            f"Arquivo de dados não encontrado: {DATA_PATH}. "
            "Disponibilize os dados em data/regressao/imoveis.csv."
        )
    frame = pd.read_csv(DATA_PATH)
    missing = sorted(set(REQUIRED_COLUMNS) - set(frame.columns))
    if missing:
        raise ValueError(f"Colunas obrigatórias ausentes no CSV: {missing}.")
    frame = frame.loc[:, REQUIRED_COLUMNS].apply(pd.to_numeric, errors="coerce").dropna()
    if not np.isfinite(frame.to_numpy(dtype=float)).all():
        raise ValueError("As variáveis do modelo devem conter apenas valores finitos.")
    if len(frame) <= len(MULTIPLE_PREDICTORS) + 1:
        raise ValueError("São necessárias mais observações completas que parâmetros do modelo.")
    if frame["area"].nunique() < 2:
        raise ValueError("A variável 'area' precisa variar para ajustar a regressão.")
    return frame


def main() -> None:
    data = load_data()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    y = data["preco"]
    simple_x = sm.add_constant(data[["area"]], has_constant="add")
    simple_model = sm.OLS(y, simple_x).fit()
    multiple_x = sm.add_constant(data[MULTIPLE_PREDICTORS], has_constant="add")
    multiple_model = sm.OLS(y, multiple_x).fit()

    area_prediction = simple_model.get_prediction(
        sm.add_constant(pd.DataFrame({"area": [80.0]}), has_constant="add")
    ).summary_frame(alpha=0.05).iloc[0]
    simple_ci = simple_model.conf_int(alpha=0.05).loc["area"].tolist()

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.scatter(data["area"], y, alpha=0.7, edgecolors="none")
    area_grid = np.linspace(data["area"].min(), data["area"].max(), 200)
    fitted_grid = simple_model.predict(
        sm.add_constant(pd.DataFrame({"area": area_grid}), has_constant="add")
    )
    ax.plot(area_grid, fitted_grid, color="#C00000", linewidth=2)
    ax.set(title="Preço e área útil", xlabel="Área (m²)", ylabel="Preço")
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "q3_simples.png", dpi=160)
    plt.close(fig)

    simple_residuals = simple_model.resid
    simple_fitted = simple_model.fittedvalues
    simple_standardized = simple_model.get_influence().resid_studentized_internal
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
    axes[0].scatter(simple_fitted, simple_residuals, alpha=0.7)
    axes[0].axhline(0, color="#C00000", linestyle="--")
    axes[0].set(title="Resíduos vs. ajustados", xlabel="Ajustados", ylabel="Resíduos")
    sm.qqplot(simple_model.resid, line="45", ax=axes[1], fit=True)
    axes[1].set_title("Gráfico Q-Q normal")
    axes[2].scatter(data["area"], simple_residuals, alpha=0.7)
    axes[2].axhline(0, color="#C00000", linestyle="--")
    axes[2].set(title="Resíduos vs. área", xlabel="Área (m²)", ylabel="Resíduos")
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "q3_diagnostico_simples.png", dpi=160)
    plt.close(fig)

    multiple_residuals = multiple_model.resid
    multiple_fitted = multiple_model.fittedvalues
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
    axes[0].scatter(multiple_fitted, multiple_residuals, alpha=0.7)
    axes[0].axhline(0, color="#C00000", linestyle="--")
    axes[0].set(title="Resíduos vs. ajustados", xlabel="Ajustados", ylabel="Resíduos")
    sm.qqplot(multiple_residuals, line="45", ax=axes[1], fit=True)
    axes[1].set_title("Gráfico Q-Q normal")
    axes[2].scatter(multiple_fitted, np.sqrt(np.abs(multiple_model.get_influence().resid_studentized_internal)), alpha=0.7)
    axes[2].set(title="Escala-localização", xlabel="Ajustados", ylabel="√|resíduo studentizado|")
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "q3_diagnostico_multiplo.png", dpi=160)
    plt.close(fig)

    design = sm.add_constant(data[MULTIPLE_PREDICTORS], has_constant="add")
    vif = {
        column: finite_number(
            variance_inflation_factor(design.to_numpy(dtype=float), index)
        )
        for index, column in enumerate(design.columns)
        if column != "const"
    }

    result = {
        "n": int(len(data)),
        "simple_model": model_results(simple_model),
        "multiple_model": model_results(multiple_model),
        "simple_slope_ci95": [finite_number(value) for value in simple_ci],
        "simple_exploration": {
            "sample_covariance_price_area": finite_number(
                data["preco"].cov(data["area"])
            ),
            "pearson_correlation_price_area": finite_number(
                data["preco"].corr(data["area"])
            ),
        },
        "prediction_area80": {
            "area": 80.0,
            "expected_mean": finite_number(area_prediction["mean"]),
            "mean_ci95": [
                finite_number(area_prediction["mean_ci_lower"]),
                finite_number(area_prediction["mean_ci_upper"]),
            ],
            "prediction_interval95": [
                finite_number(area_prediction["obs_ci_lower"]),
                finite_number(area_prediction["obs_ci_upper"]),
            ],
        },
        "simple_diagnostics": diagnostics(simple_model, data[["area"]]),
        "multiple_diagnostics": diagnostics(multiple_model, data[MULTIPLE_PREDICTORS]),
        "vif": vif,
        "model_comparison": {
            "simple_r_squared": finite_number(simple_model.rsquared),
            "multiple_r_squared": finite_number(multiple_model.rsquared),
            "simple_adjusted_r_squared": finite_number(simple_model.rsquared_adj),
            "multiple_adjusted_r_squared": finite_number(multiple_model.rsquared_adj),
            "simple_area_coefficient": finite_number(simple_model.params["area"]),
            "multiple_area_coefficient": finite_number(multiple_model.params["area"]),
        },
    }
    with (OUTPUT_DIR / "q3_resultados.json").open("w", encoding="utf-8") as output:
        json.dump(result, output, ensure_ascii=False, indent=2, allow_nan=False)
        output.write("\n")

    print(f"Resultados da Q3 salvos em {OUTPUT_DIR.relative_to(ROOT)}/.")


if __name__ == "__main__":
    main()
