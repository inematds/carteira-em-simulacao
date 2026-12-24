# Carteira em Simulação

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Carteira em Simulação](guia/assets/banner.jpg)](https://inematds.github.io/carteira-em-simulacao/guia/)

> **Meça antes de confiar.** Este kit é um exercício educativo com dados fictícios. Não é recomendação de investimento. Ele lê arquivos locais, sem corretora, cotações pela internet ou ordens reais. Os números de exemplo não preveem ganhos.

## O que é

Você quer saber como as decisões de um agente se comparam a um índice mantido do início ao fim. Este kit local reproduz compras e vendas de exemplo usando duas tabelas. Ele desconta uma tarifa por operação, mostra a maior queda e aponta decisões sem motivo escrito. Para usar, basta Python e os dados fictícios já incluídos.

[Guia e trilha de aprendizado](https://inematds.github.io/carteira-em-simulacao/guia/) · [Construir do zero](PLAYBOOK.md) · [Simulador](simulador.py)

🎬 Vídeo: https://www.youtube.com/watch?v=W00R4GIyat8 (Short, 51 s: quanto o agente gastou em taxas? Exemplo com dados fictícios)

**Pedido para começar com a sua IA:** Leia este repositório, rode os três exemplos com dados fictícios e compare o saldo final, a referência, as taxas e a pior queda. Mostre quais decisões ficaram sem justificativa escrita. Mantenha tudo no computador.

## Quanto custa

Nada: o guia e o kit são gratuitos, e a simulação roda no seu computador só com Python, sem conta e sem cobrança por uso. A IA é opcional: se você colar nela o pedido pronto, gasta o limite do plano que já tem. Preço do plano? Confira o preço no site oficial.

- **🧠 IA:** Opcional. Com o pedido pronto, ela roda os exemplos, compara os resultados ou refaz o simulador. Isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** O simulador lê as tabelas, desconta a tarifa fictícia e compara com o índice. Os testes conferem as contas. Tudo roda em Python, sem gastar IA.

## O que vem no kit

Este kit serve para você medir as decisões registradas de um agente, com a tarifa de cada operação descontada, e comparar o resultado com um índice parado. Para isso, você recebe:

**As peças principais**

- **[Simulador da carteira](simulador.py)**: refaz as compras e vendas registradas, desconta a tarifa fixa de cada uma e mostra o saldo dia a dia ao lado do índice.
- **[Tabela de preços fictícios](exemplos/precos.csv)**: traz quatro sessões (dias de negociação) com os preços de um ativo inventado e do índice de comparação.
- **[Três registros de decisões](exemplos)**: mostram três regras de exemplo, com data, quantidade e motivo quando registrado; uma compra está sem motivo, de propósito.

**O que vem junto**

- **[Três relatórios prontos](exemplos)**: mostram saldo final, pior queda, total de tarifas e decisões sem motivo escrito, para você comparar com a sua rodada.
- **[Manual para construir do zero](PLAYBOOK.md)**: ensina a montar a simulação passo a passo e traz um pedido pronto para a sua IA refazer o programa.
- **[Testes de conferência](tests/test_simulador.py)**: conferem em 12 casos as contas e a recusa de erros, como falta de dinheiro, preço ausente ou número inválido.

## Instalação técnica

Python 3.12.3 verificado em Linux em 22/12/2026. Sem pacotes adicionais ou conta. O endereço para baixar o código é https://github.com/inematds/carteira-em-simulacao.

## O processo, do início ao fim

1. 🧠 Você baixa o kit e entra na pasta.

   ```sh
   git clone https://github.com/inematds/carteira-em-simulacao.git
   cd carteira-em-simulacao
   ```

2. ⚙️ O simulador processa os três agentes de regras fixas representados por CSVs, sem modelo.

   ```sh
   for nome in manter girar tardio; do
     python3 simulador.py --precos exemplos/precos.csv --decisoes "exemplos/$nome.csv" --referencia REF --capital 1000 --custo 5
   done
   ```

3. 🧠 Você lê os relatórios e replica a rodada com seus arquivos locais seguindo os mesmos cabeçalhos.

4. ⚙️ A suíte verifica 12 casos, incluindo tarifa, caixa, posição, ordem intradia, preço ausente, dados inválidos e comparação com o índice.

   ```sh
   python3 -m unittest discover -s tests -v
   ```

## Como ler a rodada

Valores fictícios, calculados em 22/12/2026 nesta máquina. Todos começam com 1.000 e enfrentam a mesma série de quatro sessões. O índice REF sobe de 100 para 102, então a carteira de referência termina em 1.020.

| Regra | Saldo final | Diferença para o índice | Pior queda | Operações | Tarifa total | Sem motivo |
|---|---:|---:|---:|---:|---:|---:|
| Manter | 1.045 | +2,5 pp | 18,26% | 1 | 5 | 0 |
| Girar | 1.230 | +21 pp | 0,50% | 4 | 20 | 1 |
| Entrar tarde | 790 | −23 pp | 21% | 2 | 10 | 0 |

Os relatórios completos estão em [exemplos](exemplos/). O saldo e a queda incorporam as tarifas. A coluna de tarifa mostra o total diretamente cobrado. A referência acompanha o índice com o mesmo capital inicial do primeiro ao último dia, sem rebalanceamento ou taxa no modelo. A pior queda mede a maior distância percentual de um pico anterior, contando o capital inicial como primeiro pico. Um motivo preenchido indica que há texto no registro. Julgar a qualidade desse motivo cabe a você.

## Seus dados

- Preços: `data,ativo,preco`. Informe preços positivos, incluindo o índice em todas as datas e cada posição aberta nos dias em que precisa ser avaliada.
- Decisões: `data,ativo,operacao,quantidade,motivo`. Use `compra` ou `venda`, quantidade positiva e motivo escrito ou vazio. As datas usam `AAAA-MM-DD` e os decimais usam ponto.
- A execução usa o preço da linha do ativo no dia da decisão. Separe previamente os preços disponíveis no momento da decisão se quiser evitar usar informação futura. Ordens do mesmo dia seguem a ordem do arquivo.
- O exercício usa uma moeda, uma tarifa fixa e posições compradas. Dividendos, impostos, diferença entre preço pedido e executado, opções e liquidação forçada ficam fora do cálculo. O último saldo marca as posições abertas pelo preço da última sessão.

[Trade com Agentes](https://inematds.github.io/trade-com-agentes/guia/) documenta a organização de outro desafio de sete pregões. Aqui você tem uma régua reproduzível para medir decisões que já foram registradas.
