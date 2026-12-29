import subprocess
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from dupla_cli import cli

ROOT = Path(__file__).resolve().parents[1]


class CLITest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.destino = Path(self.temp.name) / "projeto com espaços"
        self.destino.mkdir()

    def run_cli(self, *args):
        env = dict(os.environ, PYTHONIOENCODING="utf-8")
        return subprocess.run([sys.executable, "-m", "dupla_cli", *args, "--destino", str(self.destino)],
                              cwd=ROOT, text=True, encoding="utf-8", capture_output=True,
                              stdin=subprocess.DEVNULL, env=env)

    def test_previa_nao_grava_e_iniciar_copia_modelos_originais(self):
        resultado = self.run_cli("iniciar", "--previa")
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertFalse((self.destino / "docs").exists())
        resultado = self.run_cli("iniciar")
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        original = (ROOT / "modelos/A01-pagina-de-enquadramento.md").read_bytes()
        self.assertEqual((self.destino / "docs/dupla/enquadramento.md").read_bytes(), original)
        self.assertEqual(len(list((self.destino / "docs/dupla").glob("*.md"))), 4)

    def test_conflito_nao_modifica_existente_nem_cria_restantes(self):
        pasta = self.destino / "docs/dupla"
        pasta.mkdir(parents=True)
        (pasta / "contexto.md").write_text("conteúdo existente", encoding="utf-8")
        resultado = self.run_cli("iniciar")
        self.assertNotEqual(resultado.returncode, 0)
        self.assertEqual((pasta / "contexto.md").read_text(encoding="utf-8"), "conteúdo existente")
        self.assertFalse((pasta / "enquadramento.md").exists())

    def test_contrato_preserva_pendencias_e_nao_sobrescreve(self):
        resultado = self.run_cli("contrato", "T-01", "--objetivo", "Atualizar telefone")
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        arquivo = self.destino / "docs/dupla/tarefas/t-01.md"
        conteudo = arquivo.read_text(encoding="utf-8")
        self.assertIn("Atualizar telefone", conteudo)
        self.assertIn("Pendente de decisão", conteudo)
        self.assertNotEqual(self.run_cli("contrato", "T-01").returncode, 0)
        self.assertEqual(arquivo.read_text(encoding="utf-8"), conteudo)

    def test_dossie_nao_inventa_verificacao_e_git_ausente_e_explicito(self):
        resultado = self.run_cli("evidencias", "exemplo", "--git")
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        conteudo = (self.destino / "docs/dupla/evidencias/exemplo.md").read_text(encoding="utf-8")
        self.assertIn("Não disponível", conteudo)
        self.assertIn("Não verificado", conteudo)
        self.assertIn("não executa testes", conteudo)

    def test_prontidao_e_decisao_sao_propostas(self):
        self.assertEqual(self.run_cli("prontidao", "teste", "--pendente").returncode, 0)
        prontidao = (self.destino / "docs/dupla/prontidao/teste.md").read_text(encoding="utf-8")
        self.assertEqual(prontidao.count("| Não avaliado |"), 8)
        self.assertEqual(self.run_cli("decisao", "0001-dados", "--titulo", "Banco de dados").returncode, 0)
        decisao = (self.destino / "docs/decisoes/0001-dados.md").read_text(encoding="utf-8")
        self.assertIn("Estado: Proposta", decisao)

    def test_id_nao_permite_sair_do_diretorio(self):
        resultado = self.run_cli("contrato", "../fora")
        self.assertNotEqual(resultado.returncode, 0)
        self.assertFalse((self.destino.parent / "fora.md").exists())

    def test_modelos_preservam_bytes_com_crlf(self):
        modelos = Path(self.temp.name) / "originais" / "modelos"
        modelos.mkdir(parents=True)
        for origem in cli.MODELOS:
            (modelos / origem).write_bytes(b"Linha 1\r\nLinha 2\r\n")
        with patch.object(cli, "ROOT", modelos.parent):
            self.assertEqual(cli.main(["iniciar", "--destino", str(self.destino)]), 0)
        self.assertEqual((self.destino / "docs/dupla/enquadramento.md").read_bytes(), b"Linha 1\r\nLinha 2\r\n")

    def test_impacto_copia_a09_e_nao_sobrescreve(self):
        resultado = self.run_cli("impacto", "analise-01")
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        arquivo = self.destino / "docs/dupla/impactos/analise-01.md"
        original = ROOT / "modelos/A09-registro-de-decisao-de-impacto.md"
        self.assertEqual(arquivo.read_bytes(), original.read_bytes())
        arquivo.write_text("registro preenchido", encoding="utf-8")
        self.assertNotEqual(self.run_cli("impacto", "analise-01").returncode, 0)
        self.assertEqual(arquivo.read_text(encoding="utf-8"), "registro preenchido")


if __name__ == "__main__":
    unittest.main()
