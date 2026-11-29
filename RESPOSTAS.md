# Trabalho 03 - Inferência Estatística

Execute os scripts com os dados do professor em `data/` e use os JSONs em
`resultados/` para preencher os valores e conclusões abaixo. Os dados não são
incluídos nesta entrega. Não invente resultados antes de executar os scripts.

## Q1 - Bootstrapping

### (i) Análise exploratória

![Distribuição dos tempos de resposta](resultados/q1_exploracao.png)

O histograma e o boxplot mostram [descrever forma, assimetria e possíveis
valores extremos com base nos gráficos].

### (ii) Estatísticas descritivas

O conjunto contém **[n]** observações. Média: **[mean] ms**; mediana:
**[median] ms**; desvio padrão amostral: **[sd] ms**; intervalo interquartil:
**[iqr] ms**. [Comparar média e mediana e justificar se a mediana representa
melhor o tempo típico.]

### (iii) Erro padrão bootstrap da mediana

Com 10.000 reamostras com reposição e semente 1625, o erro padrão da mediana
foi **[median_se] ms**. Ele estima a variabilidade da mediana amostral entre
amostras do mesmo tamanho obtidas do processo representado pelos dados.

### (iv) IC bootstrap percentil da mediana

O IC de 95% foi **[median_ci95] ms**. Em termos acessíveis, [interpretar o
intervalo sem afirmar que há 95% de probabilidade de o parâmetro fixo estar
nele].

### (v) IC bootstrap percentil da média

![Distribuições bootstrap](resultados/q1_bootstrap.png)

O IC de 95% da média foi **[mean_bootstrap_ci95] ms**. Em comparação com o
intervalo da mediana, [comparar amplitude e adequação para resumir o
comportamento típico].

### (vi) IC paramétrico da média

O IC normal aproximado de 95% foi **[mean_parametric_ci95] ms**. Comparado ao
IC bootstrap, [descrever diferenças e o que sugerem sobre a aproximação
paramétrica neste conjunto].

## Q2 - Teste de permutação

### (i) Exploração

![Comparação dos tempos por algoritmo](resultados/q2_exploracao.png)

Os gráficos indicam [comparar centro, dispersão, assimetria e valores extremos].

### (ii)-(iii) Estatística e hipóteses

Usamos a diferença de medianas **mediana(A) − mediana(B)**, uma medida robusta
a valores extremos. O teste bilateral considera H₀: as distribuições dos tempos
são iguais, contra Hₐ: as distribuições diferem.

### (iv)-(v) Permutação, decisão e interpretação

Com 10.000 permutações, a diferença observada foi **[observed_statistic] ms** e
o valor-p foi **[permutation_pvalue]**. Para α = 0,05, a decisão foi
**[decision]**. A distribuição nula empírica está em
[resultados/q2_distribuicao_nula.png](resultados/q2_distribuicao_nula.png).
No contexto, [explicar a decisão e a direção/tamanho observados sem confundir
ausência de evidência com prova de igualdade].

### (vi) Comparação com o teste de Welch

O teste t de Welch resultou em t = **[welch_t_statistic]**, gl =
**[welch_df]** e valor-p = **[welch_pvalue]**. [Comparar as conclusões e
observar que o teste t compara médias, enquanto o teste de permutação aqui usa
diferença de medianas.]

## Q3 - Regressão linear

### 5.1 Regressão simples

![Preço em função da área](resultados/q3_simples.png)

Covariância amostral: **[sample_covariance_price_area]**; correlação de
Pearson: **[pearson_correlation_price_area]**. [Interpretar direção e força da
associação.]

Modelo ajustado: **preço = [intercepto] + [inclinação] × área**. O intercepto
representa o preço estimado para área zero e [discutir se essa extrapolação é
praticamente interpretável]. O coeficiente de área é **[inclinação]** (EP =
**[erro padrão]**, t = **[estatística t]**, p = **[valor-p]**, IC 95% =
**[simple_slope_ci95]**). R² = **[r_squared]**; erro padrão da regressão =
**[regression_standard_error]**. [Interpretar essas medidas e o teste de
β₁ = 0.]

Para área de 80 m², o preço médio esperado é **[expected_mean]**, com IC 95%
**[mean_ci95]**; o intervalo de predição de 95% é
**[prediction_interval95]**. O intervalo de predição é mais largo porque
inclui a incerteza de uma observação individual além da incerteza da média.

### 5.2 Diagnóstico do modelo simples

![Diagnósticos do modelo simples](resultados/q3_diagnostico_simples.png)

Nos gráficos de resíduos versus ajustados, Q-Q e resíduos versus área,
[comentar linearidade, homocedasticidade, normalidade aproximada e pontos
atípicos]. Teste de Breusch-Pagan: p = **[breusch_pagan_lm_pvalue]**;
resíduos studentizados com módulo acima de 3: **[observations...]**.
Conclusão sobre adequação: [preencher com base nos diagnósticos; discutir
limitações].

### 5.3 Regressão múltipla

Modelo: preço explicado por área, quartos, banheiros, idade e distância do
centro. Apresente os coeficientes e erros padrão do JSON `multiple_model` e
interprete cada coeficiente como associação parcial, mantendo as demais
variáveis constantes. R² = **[r_squared]**; R² ajustado =
**[adjusted_r_squared]**; teste F global: F = **[f_statistic]**, p =
**[f_pvalue]**. Discuta os testes t individuais usando `p_values`.

O VIF por variável é: **[vif]**. [Discutir eventual multicolinearidade.] O
coeficiente de área passou de **[simple_area_coefficient]** no modelo simples
para **[multiple_area_coefficient]** no múltiplo. [Interpretar a diferença e
comparar R², R² ajustado e erro padrão residual.]

![Diagnósticos do modelo múltiplo](resultados/q3_diagnostico_multiplo.png)

Os diagnósticos do modelo múltiplo sugerem [avaliar padrão dos resíduos,
variância, normalidade aproximada e observações atípicas].

### 5.4 Discussão final

1. **Variáveis mais relevantes:** [justificar usando magnitude, incerteza,
   testes e contexto; não usar apenas valores-p].
2. **Interpretação causal:** as regressões observacionais identificam
   associações, não efeitos causais; possíveis confundidores e seleção não
   controlada impedem uma conclusão causal.
3. **Limitações:** [discutir forma funcional linear, amostra, variáveis
   omitidas, pressupostos dos resíduos e extrapolação].
4. **Novas variáveis:** [sugerir características do imóvel e da localização,
   por exemplo conservação, tipo de imóvel, bairro, vagas, andar e data do
   anúncio].