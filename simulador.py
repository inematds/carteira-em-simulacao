"""Reexecuta decisões registradas em CSV sobre uma série diária local."""

import argparse
import csv
import json
from collections import defaultdict
from datetime import date
from decimal import Decimal, InvalidOperation

ZERO = Decimal(0)
CEM = Decimal(100)


def numero(valor, minimo=ZERO, exclusivo=False):
    try:
        convertido = Decimal(valor)
    except InvalidOperation as exc:
        raise ValueError(f"número inválido: {valor!r}") from exc
    if not convertido.is_finite() or convertido < minimo or (exclusivo and convertido == minimo):
        raise ValueError(f"número fora do intervalo: {valor!r}")
    return convertido


def ler_csv(caminho, campos):
    with open(caminho, newline="", encoding="utf-8-sig") as arquivo:
        leitor = csv.DictReader(arquivo, strict=True)
        cabecalho = leitor.fieldnames or []
        if len(cabecalho) != len(campos) or set(cabecalho) != set(campos):
            raise ValueError(f"{caminho}: cabeçalho esperado: {','.join(campos)}")
        for linha in leitor:
            if None in linha or any(valor is None for valor in linha.values()):
                raise ValueError(f"{caminho}:{leitor.line_num}: número de colunas incorreto")
            yield leitor.line_num, {chave: valor.strip() for chave, valor in linha.items()}


def ler_precos(caminho):
    precos = defaultdict(dict)
    for linha, dado in ler_csv(caminho, ("data", "ativo", "preco")):
        try:
            dia = date.fromisoformat(dado["data"])
            ativo = dado["ativo"]
            if not ativo or ativo in precos[dia]:
                raise ValueError("ativo vazio ou preço repetido no mesmo dia")
            precos[dia][ativo] = numero(dado["preco"], exclusivo=True)
        except ValueError as exc:
            raise ValueError(f"{caminho}:{linha}: {exc}") from exc
    return precos


def ler_decisoes(caminho):
    decisoes = defaultdict(list)
    for linha, dado in ler_csv(caminho, ("data", "ativo", "operacao", "quantidade", "motivo")):
        try:
            dia = date.fromisoformat(dado["data"])
            ativo = dado["ativo"]
            operacao = dado["operacao"].lower()
            if not ativo or operacao not in {"compra", "venda"}:
                raise ValueError("informe um ativo e a operação compra ou venda")
            quantidade = numero(dado["quantidade"], exclusivo=True)
            decisoes[dia].append((linha, ativo, operacao, quantidade, dado["motivo"]))
        except ValueError as exc:
            raise ValueError(f"{caminho}:{linha}: {exc}") from exc
    return decisoes


def simular(precos, decisoes, referencia, capital, custo):
    dias = sorted(precos)
    if not dias:
        raise ValueError("a série de preços está vazia")
    if decisoes.keys() - precos.keys():
        dia = min(decisoes.keys() - precos.keys())
        raise ValueError(f"{dia}: decisão sem sessão de preços")
    if any(referencia not in precos[dia] for dia in dias):
        raise ValueError(f"referência {referencia} precisa ter preço em todas as sessões")

    caixa = pico = capital
    queda = ZERO
    posicoes = {}
    operacoes = 0
    sem_motivo = []
    serie = []
    preco_inicial = precos[dias[0]][referencia]
    for dia in dias:
        cotacoes = precos[dia]
        for linha, ativo, operacao, quantidade, motivo in decisoes.get(dia, []):
            if ativo not in cotacoes:
                raise ValueError(f"decisões linha {linha}: {ativo} sem preço em {dia}")
            valor = quantidade * cotacoes[ativo]
            saldo = posicoes.get(ativo, ZERO)
            if operacao == "compra":
                if caixa < valor + custo:
                    raise ValueError(f"decisões linha {linha}: caixa insuficiente com a tarifa")
                caixa -= valor + custo
                posicoes[ativo] = saldo + quantidade
            else:
                if quantidade > saldo:
                    raise ValueError(f"decisões linha {linha}: posição insuficiente")
                if caixa + valor < custo:
                    raise ValueError(f"decisões linha {linha}: caixa insuficiente para a tarifa")
                caixa += valor - custo
                if saldo == quantidade:
                    del posicoes[ativo]
                else:
                    posicoes[ativo] = saldo - quantidade
            operacoes += 1
            if not motivo:
                sem_motivo.append({"linha_csv": linha, "data": dia.isoformat(), "ativo": ativo,
                                   "operacao": operacao, "quantidade": str(quantidade)})

        faltantes = posicoes.keys() - cotacoes.keys()
        if faltantes:
            raise ValueError(f"{dia}: posição aberta sem preço: {', '.join(sorted(faltantes))}")
        patrimonio = caixa + sum(quantidade * cotacoes[ativo] for ativo, quantidade in posicoes.items())
        valor_referencia = capital * (cotacoes[referencia] / preco_inicial)
        pico = max(pico, patrimonio)
        queda = max(queda, CEM * (pico - patrimonio) / pico)
        serie.append({"data": dia.isoformat(), "carteira": patrimonio, "referencia": valor_referencia})

    taxas = operacoes * custo
    return {
        "capital_inicial": capital, "patrimonio_final": patrimonio,
        "ativo_referencia": referencia, "referencia_final": valor_referencia,
        "retorno_liquido_pct": CEM * (patrimonio - capital) / capital,
        "retorno_referencia_pct": CEM * (valor_referencia - capital) / capital,
        "diferenca_pp": CEM * (patrimonio - valor_referencia) / capital,
        "pior_queda_pct": queda, "operacoes": operacoes,
        "custo_total": taxas, "custo_pct_capital": CEM * taxas / capital,
        "decisoes_sem_motivo": sem_motivo, "serie_diaria": serie,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--precos", required=True)
    parser.add_argument("--decisoes", required=True)
    parser.add_argument("--referencia", required=True)
    parser.add_argument("--capital", required=True)
    parser.add_argument("--custo", required=True, help="tarifa fixa por compra ou venda")
    args = parser.parse_args()
    try:
        resultado = simular(
            ler_precos(args.precos), ler_decisoes(args.decisoes), args.referencia,
            numero(args.capital, exclusivo=True), numero(args.custo),
        )
    except (ValueError, OSError, csv.Error, ArithmeticError) as exc:
        parser.error(str(exc))
    print(json.dumps(resultado, ensure_ascii=False, indent=2, default=str))


if __name__ == "__main__":
    main()
