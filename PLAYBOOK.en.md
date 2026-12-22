# Build Carteira em Simulação

You’ll turn recorded decisions into a daily table of portfolio value, costs, and drawdown alongside an index held over the same period. The process is local and manual. Python 3.12.3 and Linux were verified on 22/12/2026. The code and sample files are free.

```text
Daily prices + recorded decisions → validation → daily cash and positions
                                              → report with benchmark and costs
```

## File tree

- `simulador.py` reads the files, accounts for trades, and prints the report.
- `exemplos/precos.csv` contains fictional prices for four trading sessions.
- `exemplos/manter.csv`, `girar.csv`, and `tardio.csv` record the sample strategies that have already been run.
- `exemplos/relatorio-*.json` stores the output from the three runs.
- `tests/test_simulador.py` checks the calculations and input limits.

## From an empty folder to the report

**Before you start**, the kit’s output is in Portuguese.

1. 🧠 In an empty folder, copy the code and sample files you’ll use.

   ```sh
   git clone https://github.com/inematds/carteira-em-simulacao.git origem
   mkdir laboratorio
   cp origem/simulador.py laboratorio/
   cp -r origem/exemplos origem/tests laboratorio/
   cd laboratorio
   python3 -m unittest discover -s tests -v
   ```

   Expect 12 tests and `OK` (all tests passed).

2. 🧠 Read `exemplos/precos.csv` and `exemplos/girar.csv` to see the two CSV headers. If you’re rebuilding the engine with Codex or Claude Code, use this prompt.

   > Use the Python standard library. Read daily prices by asset and trade orders from CSV files. Apply a fixed fee to each buy or sell. Validate cash, position, and price before executing each order. Calculate portfolio value each day, compare it with the buy-and-hold index, and report the drawdown from the previous peak. List any rows with no recorded reason. Run the project’s tests. The kit’s responses are in Portuguese. Translate them into English for the person using it.

3. ⚙️ Generate a report and compare it with the known result.

   ```sh
   python3 simulador.py --precos exemplos/precos.csv --decisoes exemplos/girar.csv --referencia REF --capital 1000 --custo 5 > resultado.json
   diff -u exemplos/relatorio-girar.json resultado.json
   ```

   Expect `diff` to finish with no differences. The sample portfolio ends at 1,230, the index ends at 1,020, and fees total 20.

4. 🧠 Make a copy of the CSV files and try a different fee. Keep prices, orders, and starting capital the same so you can attribute any difference to the fee. If an order can no longer be executed, the program stops and identifies the row in the input file.

## Operation and troubleshooting

The kit runs when you invoke the program. To archive your runs, redirect the output to a different file for each scenario. Error messages go to standard error. Fix missing prices in the CSV. If there’s insufficient cash, review the quantity or the recorded rule. Changes to a scenario are recorded in the input file and can be checked manually.
