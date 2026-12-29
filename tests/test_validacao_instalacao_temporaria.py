import os
import subprocess
import sys
import unittest
from pathlib import Path

class ValidacaoTemporaria(unittest.TestCase):
    def test_instalacao_em_ambiente_limpo(self):
        env = dict(os.environ, DUPLA_TESTAR_INSTALACAO="1", PYTHONIOENCODING="utf-8")
        resultado = subprocess.run([sys.executable, str(Path(__file__).with_name("test_instalacao.py"))],
                                   capture_output=True, text=True, encoding="utf-8", env=env, timeout=240)
        self.assertEqual(resultado.returncode, 0, resultado.stdout + resultado.stderr)
