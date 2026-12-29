"""Validação opt-in de wheel e sdist; requer acesso ao índice para construir."""

import base64
import hashlib
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


@unittest.skipUnless(os.environ.get("DUPLA_TESTAR_DISTRIBUICAO") == "1", "construção de distribuição é opt-in")
class TesteDistribuicao(unittest.TestCase):
    def executar(self, args, cwd, env):
        resultado = subprocess.run([str(x) for x in args], cwd=cwd, env=env, capture_output=True,
                                   text=True, encoding="utf-8", errors="replace", timeout=240)
        self.assertEqual(resultado.returncode, 0, resultado.stdout + resultado.stderr)
        return resultado

    def python_venv(self, pasta):
        scripts = pasta / ("Scripts" if os.name == "nt" else "bin")
        return scripts / ("python.exe" if os.name == "nt" else "python")

    def test_construir_verificar_e_instalar_wheel_e_sdist(self):
        env = dict(os.environ, PYTHONIOENCODING="utf-8", PIP_DISABLE_PIP_VERSION_CHECK="1", PIP_NO_INPUT="1")
        env.pop("PYTHONPATH", None)
        with tempfile.TemporaryDirectory() as temp:
            pasta = Path(temp)
            fonte = pasta / "fonte"
            fonte.mkdir()
            for nome in ("dupla_cli", "modelos"):
                shutil.copytree(ROOT / nome, fonte / nome, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            for nome in ("pyproject.toml", "LICENSE", "PYPI_README.md"):
                shutil.copyfile(ROOT / nome, fonte / nome)
            ferramentas = pasta / "ferramentas"
            self.executar([sys.executable, "-m", "venv", ferramentas], pasta, env)
            python_build = self.python_venv(ferramentas)
            self.executar([python_build, "-m", "pip", "install", "build", "twine"], pasta, env)
            dist = pasta / "dist"
            self.executar([python_build, "-m", "build", "--outdir", dist, fonte], pasta, env)
            wheels = list(dist.glob("*.whl"))
            sdists = list(dist.glob("*.tar.gz"))
            self.assertEqual(len(wheels), 1)
            self.assertEqual(len(sdists), 1)
            self.executar([python_build, "-m", "twine", "check", wheels[0], sdists[0]], pasta, env)
            with zipfile.ZipFile(wheels[0]) as arquivo:
                nomes = arquivo.namelist()
                self.assertIn("dupla_cli/modelos/A01-pagina-de-enquadramento.md", nomes)
                self.assertIn("dupla_cli/modelos/A09-registro-de-decisao-de-impacto.md", nomes)
                self.assertFalse(any(nome.lower().endswith((".pdf", ".epub")) for nome in nomes))
                self.assertTrue(any(nome.endswith(".dist-info/entry_points.txt") for nome in nomes))
            with tarfile.open(sdists[0], "r:gz") as arquivo:
                nomes = arquivo.getnames()
                self.assertTrue(any(nome.endswith("/PYPI_README.md") for nome in nomes))
                self.assertTrue(any(nome.endswith("/modelos/A09-registro-de-decisao-de-impacto.md") for nome in nomes))
                self.assertFalse(any(nome.lower().endswith((".pdf", ".epub")) for nome in nomes))
            for nome, distribuicao in (("wheel", wheels[0]), ("sdist", sdists[0])):
                ambiente = pasta / nome
                destino = pasta / ("projeto-" + nome)
                destino.mkdir()
                self.executar([sys.executable, "-m", "venv", ambiente], pasta, env)
                python = self.python_venv(ambiente)
                self.executar([python, "-m", "pip", "install", "--no-deps", distribuicao], pasta, env)
                scripts = ambiente / ("Scripts" if os.name == "nt" else "bin")
                dupla = scripts / ("dupla.exe" if os.name == "nt" else "dupla")
                self.executar([dupla, "iniciar", "--destino", destino], pasta, env)
                self.executar([dupla, "impacto", "analise", "--destino", destino], pasta, env)
                self.assertEqual((destino / "docs/dupla/enquadramento.md").read_bytes(),
                                 (ROOT / "modelos/A01-pagina-de-enquadramento.md").read_bytes())
                self.assertEqual((destino / "docs/dupla/impactos/analise.md").read_bytes(),
                                 (ROOT / "modelos/A09-registro-de-decisao-de-impacto.md").read_bytes())
            for arquivo in (wheels[0], sdists[0]):
                dados = arquivo.read_bytes()
                print(f"ARTEFATO {arquivo.name} SHA256 {hashlib.sha256(dados).hexdigest()}")
                if os.environ.get("DUPLA_EXPORTAR_ARTEFATOS") == "1":
                    print(f"ARTEFATO_BASE64 {arquivo.name} {base64.b64encode(dados).decode('ascii')}")


if __name__ == "__main__":
    unittest.main()
