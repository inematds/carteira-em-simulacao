# Carteira em Simulação

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Carteira em Simulação](guia/assets/banner-en.jpg)](https://inematds.github.io/carteira-em-simulacao/guia/en/)

> **Measure before you trust.** This kit is an educational exercise with fictional data. It does not provide investment recommendations. It reads local files and uses no broker, online quotes, or real orders. The example figures do not predict returns.

## What it is

You want to see how an agent’s decisions compare with holding an index from start to finish. This local kit replays sample buys and sells using two tables. It deducts a fee per trade, shows the maximum drawdown, and flags decisions without a written rationale. All you need is Python and the included fictional data.

[Guide and learning path](https://inematds.github.io/carteira-em-simulacao/guia/en/) · [Build from scratch](PLAYBOOK.en.md) · [Simulator](simulador.py)

🎬 Video: https://www.youtube.com/watch?v=W00R4GIyat8 (Short, 51 s, in Portuguese: how much did the agent spend on fees? Example with fictional data)

**Prompt to get started with your AI:** Read this repository, run the three examples with fictional data, and compare the final balance, benchmark, fees, and maximum drawdown. Show which decisions have no written rationale. Keep everything on the computer. The kit’s responses are in Portuguese. Translate them into English for me.

## Before you start

The kit’s output is in Portuguese.

## How much it costs

Nothing: the guide and the kit are free, and the simulation runs on your computer using only Python, with no account and no usage charges. AI is optional: if you paste the ready-made prompt into it, you use the limit of the plan you already have. Plan pricing? Check the price on the official website.

- **🧠 AI:** Optional. With the ready-made prompt, it runs the examples, compares the results, or rebuilds the simulator. This uses your plan's limit.
- **⚙️ Software, no AI:** The simulator reads the tables, deducts the fictional fee, and compares the result with the index. The tests check the math. Everything runs in Python, without using AI.

## What’s in the kit

This kit helps you evaluate an agent’s recorded decisions, account for the fee on each trade, and compare the results with holding an index from start to finish. Here’s what you get:

**The main components**

- **[Portfolio simulator](simulador.py)**: replays the recorded buys and sells, deducts a flat fee on each trade, and shows the daily balance alongside the index.
- **[Simulated price table](exemplos/precos.csv)**: lists prices for a fictional asset and the benchmark index across four trading sessions.
- **[Three decision logs](exemplos)**: show what each sample rule did, including the date, quantity, and reason when one was recorded. One buy intentionally has no reason on record.

**What else is included**

- **[Three sample reports](exemplos)**: show the final balance, biggest drop from a previous peak, total fees, and decisions with no written explanation so you can compare them with your own run.
- **[Build-from-scratch guide](PLAYBOOK.en.md)**: walks you through building the simulation step by step and includes a ready-to-use prompt for your AI to recreate the program.
- **[Verification tests](tests/test_simulador.py)**: use 12 test cases to verify the calculations and check that the simulator rejects problems like insufficient cash, missing prices, or invalid numbers.

## Technical setup

Python 3.12.3 was verified on Linux on 22/12/2026. No additional packages or account are required. Download the code at https://github.com/inematds/carteira-em-simulacao.

## The process from start to finish

1. 🧠 Download the kit and enter its directory.

   ```sh
   git clone https://github.com/inematds/carteira-em-simulacao.git
   cd carteira-em-simulacao
   ```

2. ⚙️ The simulator processes three fixed-rule agents represented by CSV files. No model is required.

   ```sh
   for nome in manter girar tardio; do
     python3 simulador.py --precos exemplos/precos.csv --decisoes "exemplos/$nome.csv" --referencia REF --capital 1000 --custo 5
   done
   ```

3. 🧠 Read the reports and repeat the simulation with your own local files using the same column headers.

4. ⚙️ The test suite covers 12 cases, including fees, cash, positions, intraday order sequencing, missing prices, invalid data, and comparison with the index.

   ```sh
   python3 -m unittest discover -s tests -v
   ```

## How to read the results

The fictional figures were calculated on this machine on 22/12/2026. Each portfolio starts with 1,000 and goes through the same four trading sessions. The REF index rises from 100 to 102, so the benchmark portfolio ends at 1,020.

| Rule | Final balance | Difference from the index | Maximum drawdown | Trades | Total fees | Missing rationale |
|---|---:|---:|---:|---:|---:|---:|
| Hold | 1,045 | +2.5 pp | 18.26% | 1 | 5 | 0 |
| Buy and sell twice | 1,230 | +21 pp | 0.50% | 4 | 20 | 1 |
| Enter late | 790 | −23 pp | 21% | 2 | 10 | 0 |

The full reports are in [exemplos](exemplos/). The balance and drawdown account for fees. The fees column shows the total charged directly. The benchmark tracks the index from the first day to the last using the same starting capital, with no rebalancing or fees in the model. Maximum drawdown measures the largest percentage decline from a previous peak, counting the starting capital as the first peak. A filled-in rationale means there is text in the record. You decide how sound the reasoning is.

## Your data

- Prices use `data,ativo,preco`. Provide positive prices for the index on every date and for each open position on the days it needs to be valued.
- Decisions use `data,ativo,operacao,quantidade,motivo`. Use `compra` or `venda`, enter a positive quantity, and write a rationale or leave the field blank. Dates use `YYYY-MM-DD`, and decimals use a period.
- The simulator executes each trade at the price listed for the asset on the decision date. To avoid using future information, filter the prices ahead of time to include only those available when the decision was made. Same-day orders are processed in file order.
- The exercise uses one currency, a fixed fee, and long positions. The calculation excludes dividends, taxes, differences between requested and executed prices, options, and forced liquidation. The final balance values open positions at the prices from the last trading session.

[Trade com Agentes](https://inematds.github.io/trade-com-agentes/guia/) documents how another seven-session challenge is organized. This kit gives you a reproducible way to measure decisions that have already been recorded.
