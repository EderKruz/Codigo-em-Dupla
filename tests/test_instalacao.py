"""Teste opt-in: cria um venv temporário e instala o projeto com pip."""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


@unittest.skipUnless(os.environ.get("DUPLA_TESTAR_INSTALACAO") == "1", "instalação com pip é opt-in")
class TesteInstalacao(unittest.TestCase):
    def test_instalacao_e_modelos_fora_da_arvore(self):
        env = dict(os.environ, PYTHONIOENCODING="utf-8", PIP_DISABLE_PIP_VERSION_CHECK="1", PIP_NO_INPUT="1")
        env.pop("PYTHONPATH", None)
        with tempfile.TemporaryDirectory() as temp:
            pasta = Path(temp)
            ambiente = pasta / "ambiente"
            destino = pasta / "projeto"
            fonte = pasta / "fonte"
            destino.mkdir()
            fonte.mkdir()
            for nome in ("dupla_cli", "modelos"):
                shutil.copytree(ROOT / nome, fonte / nome, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            for nome in ("pyproject.toml", "LICENSE", "PYPI_README.md"):
                shutil.copyfile(ROOT / nome, fonte / nome)
            subprocess.run([sys.executable, "-m", "venv", str(ambiente)], check=True, capture_output=True, env=env)
            scripts = ambiente / ("Scripts" if os.name == "nt" else "bin")
            python = scripts / ("python.exe" if os.name == "nt" else "python")
            comando = scripts / ("dupla.exe" if os.name == "nt" else "dupla")
            instalacao = subprocess.run([str(python), "-m", "pip", "install", "--no-deps", str(fonte)],
                                        cwd=pasta, capture_output=True, text=True, encoding="utf-8", env=env, timeout=180)
            self.assertEqual(instalacao.returncode, 0, instalacao.stdout + instalacao.stderr)
            for args in (("iniciar",), ("impacto", "analise-01")):
                resultado = subprocess.run([str(comando), *args, "--destino", str(destino)],
                                           cwd=pasta, capture_output=True, text=True, encoding="utf-8", env=env)
                self.assertEqual(resultado.returncode, 0, resultado.stdout + resultado.stderr)
            self.assertEqual((destino / "docs/dupla/enquadramento.md").read_bytes(),
                             (ROOT / "modelos/A01-pagina-de-enquadramento.md").read_bytes())
            self.assertEqual((destino / "docs/dupla/impactos/analise-01.md").read_bytes(),
                             (ROOT / "modelos/A09-registro-de-decisao-de-impacto.md").read_bytes())


if __name__ == "__main__":
    unittest.main()
