"""Cria uma cópia portátil da CLI usando apenas a biblioteca padrão."""

import argparse
import shutil
import tempfile
import zipapp
from pathlib import Path

from .cli import MODELOS, ROOT


def criar(saida: Path) -> None:
    if saida.exists():
        raise FileExistsError(f"Arquivo já existe: {saida}")
    fontes = list(MODELOS) + ["A09-registro-de-decisao-de-impacto.md"]
    arquivos = [ROOT / "modelos" / nome for nome in fontes]
    arquivos += [ROOT / "LICENSE", ROOT / "dupla_cli" / "cli.py", ROOT / "dupla_cli" / "__init__.py"]
    faltantes = [str(arquivo) for arquivo in arquivos if not arquivo.is_file()]
    if faltantes:
        raise FileNotFoundError("Arquivos necessários não encontrados: " + ", ".join(faltantes))
    saida.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as temp:
        pasta = Path(temp)
        cli = pasta / "dupla_cli"
        modelos = pasta / "modelos"
        cli.mkdir()
        modelos.mkdir()
        for nome in ("cli.py", "__init__.py"):
            shutil.copyfile(ROOT / "dupla_cli" / nome, cli / nome)
        for nome in fontes:
            shutil.copyfile(ROOT / "modelos" / nome, modelos / nome)
        (modelos / "__init__.py").write_text("\"\"\"Modelos do livro.\"\"\"\n", encoding="utf-8")
        (pasta / "__main__.py").write_text("from dupla_cli.cli import main\nraise SystemExit(main())\n", encoding="utf-8")
        shutil.copyfile(ROOT / "LICENSE", pasta / "LICENSE")
        # 'xb' impede sobrescrever mesmo se o caminho surgir após a verificação.
        with saida.open("xb") as arquivo:
            zipapp.create_archive(pasta, target=arquivo, compressed=True)
    print(f"Aplicativo portátil criado: {saida}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Criar o arquivo portátil da DUPLA CLI")
    parser.add_argument("--saida", required=True, type=Path, help="Caminho do arquivo .pyz a criar")
    args = parser.parse_args()
    if args.saida.suffix.lower() != ".pyz":
        parser.error("A saída deve ter extensão .pyz")
    try:
        criar(args.saida)
    except OSError as exc:
        parser.exit(1, f"Erro: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
