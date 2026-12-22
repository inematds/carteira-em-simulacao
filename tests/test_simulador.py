import tempfile
import unittest
from datetime import date
from decimal import Decimal as D
from pathlib import Path

from simulador import ler_decisoes, ler_precos, numero, simular


EXEMPLOS = Path(__file__).resolve().parents[1] / "exemplos"


class Simulacao(unittest.TestCase):
    def setUp(self):
        self.precos = ler_precos(EXEMPLOS / "precos.csv")
        self.dia = min(self.precos)

    def rodar(self, decisoes, referencia="REF", custo="5"):
        return simular(self.precos, decisoes, referencia, D(1000), D(custo))

    def test_tres_resultados_incluem_custo_e_referencia(self):
        casos = {"manter": (1045, 1, 5), "girar": (1230, 4, 20), "tardio": (790, 2, 10)}
        for nome, (final, operacoes, custo) in casos.items():
            with self.subTest(nome=nome):
                relatorio = self.rodar(ler_decisoes(EXEMPLOS / f"{nome}.csv"))
                self.assertEqual(relatorio["patrimonio_final"], D(final))
                self.assertEqual(relatorio["referencia_final"], D(1020))
                self.assertEqual(relatorio["operacoes"], operacoes)
                self.assertEqual(relatorio["custo_total"], D(custo))

    def test_queda_parte_do_pico_e_inclui_custo(self):
        relatorio = self.rodar(ler_decisoes(EXEMPLOS / "tardio.csv"))
        self.assertEqual(relatorio["pior_queda_pct"], D(21))
        self.assertEqual(relatorio["diferenca_pp"], D(-23))

    def test_decisao_sem_motivo_quando_a_linha_esta_em_branco(self):
        relatorio = self.rodar(ler_decisoes(EXEMPLOS / "girar.csv"))
        self.assertEqual(relatorio["decisoes_sem_motivo"][0]["linha_csv"], 4)
        self.assertEqual(len(relatorio["decisoes_sem_motivo"]), 1)

    def test_sem_operacoes_mantem_caixa(self):
        relatorio = self.rodar({})
        self.assertEqual(relatorio["patrimonio_final"], D(1000))
        self.assertEqual(relatorio["pior_queda_pct"], D(0))

    def test_caixa_inclui_tarifa(self):
        with self.assertRaisesRegex(ValueError, "caixa insuficiente"):
            self.rodar({self.dia: [(2, "LAB", "compra", D(100), "regra")]})

    def test_recusa_venda_sem_posicao(self):
        with self.assertRaisesRegex(ValueError, "posição insuficiente"):
            self.rodar({self.dia: [(2, "LAB", "venda", D(1), "regra")]})

    def test_preco_faltante_em_posicao_aberta(self):
        del self.precos[date(2026, 1, 6)]["LAB"]
        with self.assertRaisesRegex(ValueError, "posição aberta sem preço"):
            self.rodar(ler_decisoes(EXEMPLOS / "manter.csv"))

    def test_ordem_em_dia_sem_preco(self):
        with self.assertRaisesRegex(ValueError, "sem sessão"):
            self.rodar({date(2026, 1, 1): [(2, "LAB", "compra", D(1), "regra")]})

    def test_referencia_exige_serie_completa(self):
        del self.precos[date(2026, 1, 6)]["REF"]
        with self.assertRaisesRegex(ValueError, "todas as sessões"):
            self.rodar({})

    def test_recusa_preco_duplicado(self):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = Path(pasta) / "precos.csv"
            caminho.write_text("data,ativo,preco\n2026-01-05,A,1\n2026-01-05,A,2\n")
            with self.assertRaisesRegex(ValueError, "repetido"):
                ler_precos(caminho)

    def test_recusa_numero_invalido(self):
        for valor in ("NaN", "Infinity", "-1", "abc"):
            with self.subTest(valor=valor), self.assertRaises(ValueError):
                numero(valor)

    def test_ordem_intradias_segue_o_csv(self):
        relatorio = self.rodar({self.dia: [
            (2, "LAB", "compra", D(3), "regra"),
            (3, "LAB", "venda", D(3), "regra"),
        ]})
        self.assertEqual(relatorio["patrimonio_final"], D(990))
