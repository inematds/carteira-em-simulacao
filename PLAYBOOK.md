# Construir a Carteira em Simulação

Você vai transformar decisões registradas em uma tabela diária de saldo, custos e queda, ao lado de um índice mantido no mesmo período. O processo é local e manual. Python 3.12.3 e Linux, verificados em 22/12/2026. O código e os arquivos de exemplo são gratuitos.

```text
Preços diários + decisões registradas → validação → caixa e posições por dia
                                                  → relatório com referência e custos
```

## Árvore

- `simulador.py` lê os arquivos, contabiliza as operações e imprime o relatório.
- `exemplos/precos.csv` tem a série fictícia de quatro sessões.
- `exemplos/manter.csv`, `girar.csv` e `tardio.csv` registram as regras de brinquedo já executadas.
- `exemplos/relatorio-*.json` guarda o retorno das três rodadas.
- `tests/test_simulador.py` verifica a matemática e os limites de entrada.

## Da pasta vazia ao relatório

1. 🧠 Em uma pasta vazia, copie o código e os exemplos que serão montados.

   ```sh
   git clone https://github.com/inematds/carteira-em-simulacao.git origem
   mkdir laboratorio
   cp origem/simulador.py laboratorio/
   cp -r origem/exemplos origem/tests laboratorio/
   cd laboratorio
   python3 -m unittest discover -s tests -v
   ```

   Esperado: 12 testes e `OK`.

2. 🧠 Leia `exemplos/precos.csv` e `exemplos/girar.csv` para ver os dois cabeçalhos. Se for reconstruir o motor com Codex ou Claude Code, use este pedido.

   > Use a biblioteca padrão Python. Leia preço diário por ativo e ordens em CSV. Aplique uma taxa fixa a cada compra ou venda. Valide dinheiro, posição e preço antes de executar. Marque o patrimônio a cada dia, compare com o índice mantido e informe a queda desde o maior saldo anterior. Liste as linhas sem motivo. Rode os testes do projeto.

3. ⚙️ Gere um relatório e compare com o resultado conhecido.

   ```sh
   python3 simulador.py --precos exemplos/precos.csv --decisoes exemplos/girar.csv --referencia REF --capital 1000 --custo 5 > resultado.json
   diff -u exemplos/relatorio-girar.json resultado.json
   ```

   Esperado: o `diff` termina sem diferenças. A carteira de exemplo fecha em 1.230, o índice em 1.020 e as taxas somam 20.

4. 🧠 Faça uma cópia dos CSVs e experimente uma segunda tarifa. Mantenha os mesmos preços, ordens e capital para atribuir a diferença à tarifa. Se uma ordem ficar inviável, a execução termina apontando a linha do registro.

## Operação e diagnóstico

O kit roda quando você chama o programa. Para arquivar as rodadas, redirecione a saída a um arquivo diferente para cada cenário. As mensagens de erro usam a saída de diagnóstico do terminal. Preço faltante precisa ser corrigido no CSV. Caixa insuficiente exige rever a quantidade ou a regra registrada. A decisão de alterar um cenário fica no arquivo de entrada e pode ser conferida manualmente.
