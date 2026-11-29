# Trabalho 03 - Inferência Estatística

Os resultados abaixo foram obtidos com os arquivos enviados pelo professor.
Os scripts foram executados a partir da raiz e aceitaram tanto os caminhos
previstos em `data/<questao>/` quanto os arquivos enviados diretamente em
`data/`.

## Q1 - Bootstrapping

### (i) Análise exploratória

![Distribuição dos tempos de resposta](resultados/q1_exploracao.png)

O histograma apresenta forte concentração entre aproximadamente 100 e 400 ms,
com uma cauda longa à direita. O boxplot confirma vários valores extremos acima
do limite superior. Portanto, a distribuição é claramente assimétrica à direita,
não aproximadamente simétrica.

### (ii) Estatísticas descritivas

O conjunto contém **360** observações. Média: **256,219 ms**; mediana:
**203,345 ms**; desvio padrão amostral: **217,339 ms**; intervalo interquartil:
**111,982 ms**. A média é 52,874 ms maior que a mediana, o que é compatível
com a assimetria positiva e com a influência dos extremos. A mediana é mais
adequada para representar um tempo típico neste problema, pois é menos afetada
por requisições excepcionalmente lentas.

### (iii) Erro padrão bootstrap da mediana

Com 10.000 reamostras com reposição e semente 1625, o erro padrão da mediana
foi **5,876 ms**. Ele estima a variabilidade da mediana amostral entre
amostras do mesmo tamanho obtidas do processo representado pelos dados.

### (iv) IC bootstrap percentil da mediana

O IC percentil de 95% foi **[190,820; 215,466] ms**. Em linguagem acessível,
procedimentos de amostragem semelhantes produziriam valores centrais tipicamente
neste intervalo, e os dados fornecem evidência de que a mediana populacional está
entre esses limites.

### (v) IC bootstrap percentil da média

![Distribuições bootstrap](resultados/q1_bootstrap.png)

O IC de 95% da média foi **[234,935; 279,849] ms**. A mediana obtém um
intervalo mais baixo e mais próximo dos tempos mais frequentes; a média é
puxada pelos valores extremos da cauda direita. Assim, a mediana parece mais
adequada para resumir o comportamento típico das respostas.

### (vi) IC paramétrico da média

O IC normal aproximado de 95% foi **[233,768; 278,671] ms**. Ele é muito
próximo do intervalo bootstrap **[234,935; 279,849] ms**. Embora a distribuição
amostral seja assimétrica, o limite central do tamanho da amostra torna a
aproximação normal da média relativamente adequada neste caso.

## Q2 - Teste de permutação

### (i) Exploração

![Comparação dos tempos por algoritmo](resultados/q2_exploracao.png)

O boxplot e os histogramas indicam que o algoritmo A tem tempos geralmente mais
altos que o algoritmo B, com maior mediana e maior dispersão visual. Há uma
observação baixa no algoritmo B, mas o conjunto não apresenta uma assimetria
extrema em nenhum dos dois grupos.

### (ii)-(iii) Estatística e hipóteses

Usamos a diferença de medianas **mediana(A) − mediana(B)**, uma medida robusta
a valores extremos. O teste bilateral considera H₀: as distribuições dos tempos
são iguais, contra Hₐ: as distribuições diferem.

### (iv)-(v) Permutação, decisão e interpretação

Com 10.000 permutações, a diferença observada foi **4,870 ms** (mediana de A
menos mediana de B) e o valor-p bilateral foi **0,0090**. Para α = 0,05, a
decisão foi **rejeitar H₀**. A distribuição nula empírica está em
[resultados/q2_distribuicao_nula.png](resultados/q2_distribuicao_nula.png).
No contexto, há evidência bilateral de diferença entre os algoritmos, e a
mediana observada foi maior para A. Não se conclui que o tamanho da diferença
seja grande apenas por haver significância estatística.

### (vi) Comparação com o teste de Welch

O teste t de Welch resultou em t = **3,7178**, gl = **57,5543** e valor-p =
**0,000457**. Assim como o teste de permutação, ele fornece evidência forte de
diferência, mas o teste de Welch compara médias enquanto o procedimento de
permutação usado compara medianas.

## Q3 - Regressão linear

### 5.1 Regressão simples

![Preço em função da área](resultados/q3_simples.png)

Covariância amostral: **4781,885**; correlação de Pearson:
**0,8671**. Há associação positiva forte: imóveis com maior área tendem a
ter preços maiores.

Modelo ajustado: **preço = 32,637 + 7,321 × área**. O intercepto representa
o preço estimado para área zero, mas essa extrapolação está fora da faixa dos
dados e não tem interpretação prática útil. O coeficiente de área é
**7,321** (EP = **0,273**, t = **26,857**, p = **5,425 × 10⁻⁷⁴**, IC 95% =
**[6,784; 7,858]**). Para cada metro quadrado adicional, o modelo estima um
aumento médio de 7,321 unidades de preço, mantendo-se dentro do modelo simples.
R² = **0,7519** e o erro padrão da regressão = **107,705**. Assim, a área
explica cerca de 75,2% da variabilidade amostral do preço. O IC não contém zero
e o p é muito pequeno, portanto rejeita-se H₀: β₁ = 0.

Para área de 80 m², o preço médio esperado é **618,343**, com IC 95%
**[604,594; 632,091]**; o intervalo de predição de 95% é
**[405,722; 830,964]**. O intervalo de predição é mais largo porque
inclui a incerteza de uma observação individual além da incerteza da média.

### 5.2 Diagnóstico do modelo simples

![Diagnósticos do modelo simples](resultados/q3_diagnostico_simples.png)

Nos gráficos de resíduos versus ajustados e versus área não há padrão claramente
curvo ou forte variação sistemática, sugerindo razoável linearidade. O gráfico
Q-Q aproxima uma reta, indicando normalidade dos resíduos aproximadamente
plausível. Não foram encontrados resíduos studentizados com módulo acima de 3.
O teste de Breusch-Pagan teve p = **0,5754**, portanto não há evidência
amostral de heterocedasticidade nesse modelo. Em conjunto, o modelo simples
parece útil, mas ignora características relevantes do imóvel e da localização.

### 5.3 Regressão múltipla

O modelo múltiplo inclui área, quartos, banheiros, idade e distância do centro.
Os coeficientes ajustados são: área **5,552** (EP 0,299), quartos **20,453**
(EP 7,031), banheiros **59,295** (EP 8,294), idade **−2,280** (EP 0,482) e
distância do centro **−16,508** (EP 1,092). A interpretação é parcial: por
exemplo, cada metro quadrado adicional é associado a 5,552 unidades de preço,
mantidas constantes as demais variáveis. R² = **0,8916**; R² ajustado =
**0,8893**; teste F global: F = **385,126**, p = **9,714 × 10⁻¹¹¹**. Todos
os coeficientes individuais são estatisticamente significativos ao nível de
5%; as associações com quartos, banheiros, idade e distância têm a direção
esperada ou plausível no contexto.

Os VIF foram: área **2,707**, quartos **2,008**, banheiros **1,601**, idade
**1,052** e distância do centro **1,048**. Nenhum supera os critérios usuais
de preocupação elevada, portanto não há evidência forte de multicolinearidade.
O coeficiente de área passou de **7,321** no modelo simples para **5,552** no
múltiplo, indicando que parte da associação observada antes era compartilhada
com outras características dos imóveis. O R² aumentou de **0,7519** para
**0,8916**, o R² ajustado aumentou de **0,7509** para **0,8893**, e o erro
padrão residual caiu de **107,705** para **71,783**.

![Diagnósticos do modelo múltiplo](resultados/q3_diagnostico_multiplo.png)

Os diagnósticos do modelo múltiplo não apresentam curvatura forte nem resíduos
studentizados acima de 3. O Q-Q sugere normalidade aproximadamente plausível.
Porém, o teste de Breusch-Pagan resultou em p = **0,001266**, oferecendo
evidência de heterocedasticidade. Assim, os testes-padrão podem ter erros
padrão pouco adequados, sendo recomendável considerar erros robustos em uma
aplicação subsequente.

### 5.4 Discussão final

1. **Variáveis mais relevantes:** área, banheiros e distância do centro têm
   coeficientes ajustados substanciais e forte evidência estatística. A idade
   e a quantidade de quartos também são significativas, mas com menor efeito
   ajustado.
2. **Interpretação causal:** as regressões observacionais identificam
   associações, não efeitos causais; possíveis confundidores e seleção não
   controlada impedem uma conclusão causal.
3. **Limitações:** ambos os modelos são lineares e podem omitir formas não
   lineares, interações e outros confundidores. O modelo múltiplo apresenta
   heterocedasticidade segundo o teste de Breusch-Pagan, e as previsões não
   devem ser extrapoladas além da faixa observada.
4. **Novas variáveis:** poderiam melhorar o modelo estado de conservação, tipo
   de imóvel, vagas de garagem, andar, área adicional, proximidade de comércio
   ou transporte, bairro com maior detalhe e data do anúncio.