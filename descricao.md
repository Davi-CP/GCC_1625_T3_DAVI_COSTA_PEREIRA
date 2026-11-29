A extração disponível do PDF não preserva integralmente a formatação, paginação exata, equações e espaçamento do documento original. Posso reproduzir fielmente o texto recuperado em Markdown, mas não garantir uma réplica byte a byte do PDF.

Arquivo: GCC1625_2026_2_T3.pdf

# CEFET/RJ Escola de Informática e Computação
## Bacharelado em Ciência da Computação
### GCC1625 – Inferência Estatística
### Trabalho 03

Prof. Eduardo Bezerra  
ebezerra@cefet-rj.br  
2026.2

# Sumário

1. Objetivo e organização
2. Formato da entrega
   - 2.1 Requisitos dos scripts
   - 2.2 Arquivo de respostas e regras de correção
3. Q1 – Bootstrapping (3,0 pontos)
4. Q2 – Teste de permutação (3,0 pontos)
5. Q3 – Regressão linear: análise, inferência e diagnóstico (4,0 pontos)
   - 5.1 Regressão linear simples
   - 5.2 Diagnóstico do modelo
   - 5.3 Regressão linear múltipla
   - 5.4 Discussão final

# 1 Objetivo e organização

Este trabalho aplica bootstrapping, teste de permutação e regressão linear.

O trabalho é individual e vale 10 pontos.

As três seções de conteúdo correspondem às questões Q1–Q3.

1. Desenvolva o trabalho em Python, por meio de scripts independentes, resultados salvos em arquivos e uma análise em texto.

2. Responda a cada item e registre os procedimentos, resultados, interpretações e conclusões em `RESPOSTAS.md`.

3. O arquivo `LEIAME.txt` deve conter o link para um vídeo não listado no YouTube e a minutagem inicial de Q1–Q3. No vídeo, demonstre a execução dos scripts e explique as principais decisões e conclusões.

4. Tão relevante quanto a implementação é sua explicação sobre ela. Um item que apresente apenas código, ou apenas um valor numérico sem descrever como foi obtido, não receberá a totalidade da pontuação.

5. A entrega deve seguir o formato e os requisitos descritos na próxima seção.

# 2 Formato da entrega

Entregue um único arquivo compactado chamado:

`GCC1625_T3_SEU_NOME_COMPLETO.zip`

Não entregue notebook Jupyter.

O arquivo deve conter:

```text
GCC1625_T3_SEU_NOME_COMPLETO/
|-- q1_bootstrap.py
|-- q2_permutacao.py
|-- q3_regressao.py
|-- RESPOSTAS.md
|-- LEIAME.txt
|-- requirements.txt
\-- resultados/
    |-- q1_resultados.json
    ...
    q3_resultados.json
    \-- arquivos PNG produzidos pelos scripts


Não entregue os conjuntos de dados.

Durante a correção, eles estarão disponíveis no diretório data/; portanto, os scripts deverão acessá-los por caminhos relativos.

Os arquivos usados são:

bootstrap/tempos_api.csv
permutation/algoritmos.csv
regressao/imoveis.csv
2.1 Requisitos dos scripts
Cada script deve ser executável a partir da raiz da entrega, por exemplo:
python q1_bootstrap.py


Os scripts devem executar sem entrada interativa, sem notebook e sem acesso à Internet.

Use caminhos relativos, crie resultados/ se necessário e termine com código de saída zero quando a execução for bem-sucedida.

Use numpy.random.default_rng(1625) em toda etapa que envolva aleatoriedade.

Salve os resultados numéricos no JSON da questão e cada gráfico como arquivo PNG; não use plt.show() como única forma de apresentação.

Os scripts são independentes: nenhum pode depender da execução prévia de outro ou de arquivos produzidos por outra questão.

Nos arquivos JSON, grave valores numéricos como números JSON, intervalos como vetores [limite_inferior, limite_superior] e use codificação UTF-8.

O arquivo requirements.txt deve listar as bibliotecas externas usadas; recomenda-se limitar a solução a:

numpy
pandas
scipy
statsmodels
matplotlib
seaborn
2.2 Arquivo de respostas e regras de correção

O arquivo RESPOSTAS.md deve conter seções de Q1 a Q3, com subseções correspondentes aos itens romanos.

Inclua procedimentos, resultados, interpretações, conclusões e links relativos para os gráficos produzidos.

O código, os arquivos JSON e RESPOSTAS.md constituem as fontes primárias de evidência para a pontuação.

O vídeo será usado para confirmar as demonstrações, as explicações e a autoria da entrega. Contudo, se o vídeo estiver ausente ou inacessível, será atribuída nota zero ao trabalho.

Os critérios de cada questão serão avaliados separadamente. Para cada desconto, o agente corretor deverá indicar o critério e a evidência correspondente.

Uma abordagem diferente da solução de referência receberá a pontuação correspondente se produzir resultados corretos e satisfizer os requisitos.

Se um script estiver ausente ou não executar por erro de sintaxe, importação ou caminho, os critérios computacionais da questão receberão zero. Os critérios de análise ainda poderão ser avaliados em RESPOSTAS.md.

Não haverá desconto por escolhas meramente estilísticas de programação.

3 Q1 – Bootstrapping (3,0 pontos)

Implemente esta questão em q1_bootstrap.py.

O conjunto de dados data/bootstrap/tempos_api.csv contém tempos de resposta, em milissegundos, de requisições feitas a uma API.

Em aplicações computacionais, é comum que tempos de resposta apresentem assimetria à direita e valores extremos. Por esse motivo, a mediana pode ser uma medida mais informativa do que a média.

Nesta parte do trabalho, você deve usar bootstrapping para estudar a incerteza associada à mediana dos tempos de resposta.

(i) Realize uma análise exploratória dos tempos de resposta. Produza ao menos dois gráficos apropriados para descrever a distribuição dos dados. Comente se a distribuição parece aproximadamente simétrica ou assimétrica e se há indícios de valores extremos.

(ii) Calcule a média, a mediana, o desvio padrão e o intervalo interquartil dos tempos de resposta. Com base nesses valores e nos gráficos do item anterior, explique por que a mediana pode ser uma estatística de interesse neste problema.

(iii) Usando bootstrapping com B=10 000B = 10\,000 reamostras com reposição, estime o erro padrão da mediana. Explique claramente o que representa esse erro padrão no contexto do problema.

(iv) Construa um intervalo de confiança de 95% para a mediana usando o método dos percentis. Apresente o intervalo obtido e interprete-o em linguagem acessível.

(v) Repita o procedimento anterior para a média. Compare o intervalo de confiança obtido para a média com o intervalo obtido para a mediana. Qual dos dois parece mais adequado para resumir o comportamento típico dos tempos de resposta? Justifique.

(vi) Compare o intervalo de confiança bootstrap para a média com um intervalo de confiança paramétrico baseado na aproximação normal. Os resultados são semelhantes? O que essa comparação sugere sobre a adequação do procedimento paramétrico nesse caso?

Salve os gráficos exploratórios como:

resultados/q1_exploracao.png

e a distribuição bootstrap como:

resultados/q1_bootstrap.png

O arquivo:

resultados/q1_resultados.json

deve conter, no mínimo, as chaves:

n
mean
median
sd
iqr
bootstrap_replications
median_se
median_ci95
mean_se
mean_bootstrap_ci95
mean_parametric_ci95
Critérios de avaliação da Q1
Critério	PontosO script executa e produz o JSON e os gráficos exigidos	0,35
Realiza análise exploratória e descreve adequadamente assimetria e valores extremos	0,45
Calcula e interpreta corretamente as estatísticas descritivas	0,35
Implementa corretamente as 10.000 reamostras bootstrap e o erro padrão da mediana	0,70
Constrói e interpreta os intervalos percentis para mediana e média	0,70
Compara criticamente o intervalo bootstrap e o intervalo paramétrico da média	0,45
4 Q2 – Teste de permutação (3,0 pontos)

Implemente esta questão em q2_permutacao.py.

O arquivo data/permutation/algoritmos.csv contém tempos de execução, em milissegundos, de dois algoritmos aplicados a instâncias de mesmo tipo.

A coluna algoritmo identifica o algoritmo utilizado (A ou B), e a coluna tempo contém o tempo de execução observado.

Queremos investigar se há evidência estatística de diferença no desempenho dos dois algoritmos.

Como os tempos de execução podem não seguir uma distribuição normal e podem conter valores extremos, você deve aplicar um teste de permutação.

(i) Realize uma análise gráfica exploratória comparando os tempos de execução dos dois algoritmos. Utilize ao menos dois gráficos, como boxplots, histogramas ou gráficos de densidade. Comente os padrões observados.

(ii) Defina claramente a estatística de teste a ser utilizada. Você pode escolher a diferença de médias ou a diferença de medianas, mas deve justificar sua escolha com base nas características dos dados.

(iii) Formule as hipóteses nula e alternativa para um teste bilateral.

(iv) Aplique um teste de permutação com B=10 000B = 10\,000 permutações.

Apresente:

valor observado da estatística;
visualização da distribuição nula empírica;
valor-p;
decisão ao nível α = 0,05.

(v) Interprete o resultado no contexto do problema.

(vi) Aplique também o teste t para duas amostras independentes, assumindo variâncias populacionais desconhecidas e não necessariamente iguais.

Compare o resultado do teste paramétrico com o resultado do teste de permutação.

Salve:

resultados/q2_exploracao.png
resultados/q2_distribuicao_nula.png

O arquivo resultados/q2_resultados.json deve conter:

n_a
n_b
statistic_name
observed_statistic
permutations
permutation_pvalue
welch_t_statistic
welch_df
welch_pvalue
decision
5 Q3 – Regressão linear: análise, inferência e diagnóstico (4,0 pontos)

Implemente esta questão em q3_regressao.py.

O arquivo data/regressao/imoveis.csv contém informações sobre imóveis anunciados para venda em uma determinada cidade.

Principais variáveis:

preco
area
quartos
banheiros
idade
distancia_centro
5.1 Regressão linear simples

Considere inicialmente a relação entre preço e área útil.

(i) Realize análise exploratória:

diagrama de dispersão;
covariância amostral;
correlação de Pearson;
interpretação da correlação.

(ii) Ajuste:

precoi=β0+β1areai+εipreco_i = \beta_0 + \beta_1 area_i + \varepsilon_i

(iii) Discuta a interpretação do intercepto.

(iv) Calcule e interprete R2R^2.

(v) Calcule e interprete o erro padrão da regressão SS.

(vi) Teste:

H0:β1=0H_0:\beta_1 = 0

versus

Ha:β1≠0H_a:\beta_1 \neq 0

(vii) Construa IC de 95% para β1\beta_1.

(viii) Para área = 80:

estime o preço médio esperado;
IC de 95% da média;
intervalo de predição de 95%;
explique por que o intervalo de predição é mais largo.
5.2 Diagnóstico do modelo

(i) Resíduos versus ajustados.

Comente:

não-linearidade;
heterocedasticidade;
observações atípicas.

(ii) Gráfico Normal Q-Q.

(iii) Resíduos versus área.

(iv) Avaliação geral da adequação do modelo.

5.3 Regressão linear múltipla

Ajuste:

precoi=β0+β1areai+β2quartosi+β3banheirosi+β4idadei+β5distancia_centroi+εipreco_i = \beta_0 + \beta_1 area_i + \beta_2 quartos_i + \beta_3 banheiros_i + \beta_4 idade_i + \beta_5 distancia\_centro_i + \varepsilon_i

Inclua:

interpretação dos coeficientes;
comparação do coeficiente de área entre modelos;
R2R^2 e R2R^2 ajustado;
teste F global;
testes t individuais;
análise de significância;
cálculo de VIF;
comparação entre modelo simples e múltiplo;
análise de resíduos do modelo múltiplo.
5.4 Discussão final

Discuta:

(i) variáveis mais relevantes;

(ii) interpretação causal;

(iii) limitações do modelo;

(iv) novas variáveis que poderiam melhorar a explicação dos preços.

Salve:

resultados/q3_simples.png
resultados/q3_diagnostico_simples.png
resultados/q3_diagnostico_multiplo.png

O arquivo:

resultados/q3_resultados.json

deve conter, no mínimo:

simple_model
multiple_model
simple_slope_ci95
prediction_area80
simple_diagnostics
multiple_diagnostics
vif

Para cada modelo, registre:

coeficientes;
erros padrão;
estatísticas de teste;
valores-p;
R²;
R² ajustado (quando aplicável);
erro padrão da regressão.
Critérios de avaliação da Q3
Critério	PontosO script executa e produz o JSON e os gráficos exigidos	0,30
Realiza corretamente a exploração, o ajuste e a inferência do modelo simples	0,60
Constrói e interpreta corretamente intervalos para média e predição	0,50
Produz diagnósticos adequados e avalia criticamente as suposições do modelo simples	0,60
Ajusta, interpreta e avalia corretamente o modelo múltiplo, inclusive testes e VIF	0,90
Compara os modelos e discute limites da interpretação causal	1,10
