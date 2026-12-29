import os
import subprocess
import sys
import unittest
from pathlib import Path

@unittest.skipUnless(sys.version_info[:2] == (3, 14) and (sys.platform.startswith("linux") or os.name == "nt"), "validação temporária em Linux e Windows")
class ValidacaoTemporaria(unittest.TestCase):
    def test_artefatos(self):
        env = dict(os.environ, DUPLA_TESTAR_DISTRIBUICAO="1", PYTHONIOENCODING="utf-8")
        if sys.platform.startswith("linux"):
            env["DUPLA_EXPORTAR_ARTEFATOS"] = "1"
        resultado = subprocess.run([sys.executable, str(Path(__file__).with_name("test_distribuicao.py"))], capture_output=True, text=True, encoding="utf-8", env=env, timeout=600)
        self.assertEqual(resultado.returncode, 0, resultado.stdout + resultado.stderr)
        print(resultado.stdout)
