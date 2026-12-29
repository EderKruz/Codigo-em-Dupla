"""Gera artefatos do Método DUPLA sem executar comandos do projeto."""

from __future__ import annotations

import argparse
import importlib.resources
import importlib.util
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODELOS = {
    "A01-pagina-de-enquadramento.md": "enquadramento.md",
    "A02-pacote-de-contexto.md": "contexto.md",
    "A03-contrato-de-tarefa-do-agente.md": "contrato-modelo.md",
    "A05-dossie-de-evidencias.md": "dossie-modelo.md",
}


def texto(valor: str | None) -> str:
    """Mantém entradas em uma linha de Markdown, inclusive células de tabelas."""
    if not valor or not valor.strip():
        return "Pendente de decisão"
    return " ".join(valor.split()).replace("|", "\\|")


def identificador(valor: str) -> str:
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,79}", valor):
        raise argparse.ArgumentTypeError("Use letras sem acento, números, hífen ou sublinhado (até 80 caracteres).")
    return valor.lower()


def gravar(destino: Path, conteudo: str) -> None:
    destino.parent.mkdir(parents=True, exist_ok=True)
    with destino.open("x", encoding="utf-8", newline="\n") as arquivo:
        arquivo.write(conteudo)
    print(f"Criado: {destino}")


def diretorio_modelos():
    """Usa os recursos do pacote, da cópia do repositório ou do zipapp."""
    if importlib.util.find_spec("dupla_cli.modelos") is not None:
        return importlib.resources.files("dupla_cli.modelos")
    modelos = ROOT / "modelos"
    if modelos.is_dir():
        return modelos
    return importlib.resources.files("modelos")


def copiar_modelo(origem, destino: Path) -> None:
    """Copia os bytes do modelo sem alterar sua codificação ou quebras de linha."""
    conteudo = origem.read_bytes()
    destino.parent.mkdir(parents=True, exist_ok=True)
    with destino.open("xb") as arquivo:
        arquivo.write(conteudo)
    print(f"Criado: {destino}")


def iniciar(args: argparse.Namespace) -> None:
    pasta = args.destino / "docs" / "dupla"
    modelos = diretorio_modelos()
    fontes = [(modelos.joinpath(origem), pasta / alvo) for origem, alvo in MODELOS.items()]
    ausentes = [str(fonte) for fonte, _ in fontes if not fonte.is_file()]
    conflitos = [str(alvo) for _, alvo in fontes if alvo.exists()]
    if ausentes:
        raise ValueError("Modelos não encontrados: " + ", ".join(ausentes))
    if conflitos:
        raise ValueError("Arquivos já existem; nenhum modelo foi gravado: " + ", ".join(conflitos))
    print("Arquivos planejados:")
    for _, alvo in fontes:
        print(f"  {alvo}")
    if args.previa:
        print("Prévia: nenhum arquivo foi criado.")
        return
    for fonte, alvo in fontes:
        copiar_modelo(fonte, alvo)
    print("Adapte os modelos ao projeto; eles não são uma aprovação de trabalho.")


def pergunta(rotulo: str, valor: str | None) -> str:
    if valor is not None:
        return texto(valor)
    if not sys.stdin.isatty():
        return texto(None)
    try:
        return texto(input(f"{rotulo} (Enter = pendente): "))
    except EOFError:
        return texto(None)


def contrato(args: argparse.Namespace) -> None:
    campos = [
        ("Objetivo e critério de conclusão", args.objetivo),
        ("Escopo autorizado", args.escopo),
        ("Fora do escopo", args.fora),
        ("Fontes e autoridade", args.fontes),
        ("Invariantes", args.invariantes),
        ("Autonomia e ambiente", args.autonomia),
        ("Orçamento e limites", args.orcamento),
        ("Testes e validações exigidos", args.validacoes),
        ("Condições de parada e aprovação", args.parada),
        ("Entregáveis", args.entregaveis),
        ("Perguntas abertas e responsáveis", args.perguntas),
    ]
    destino = args.destino / "docs" / "dupla" / "tarefas" / f"{args.id}.md"
    if destino.exists():
        raise ValueError(f"Arquivo já existe: {destino}")
    linhas = [f"# Contrato de tarefa: {args.id}", "", f"Data: {date.today().isoformat()}",
              "", "Origem: respostas informadas pela pessoa; revisar antes da execução.", ""]
    for nome, valor in campos:
        linhas.extend([f"## {nome}", "", pergunta(nome, valor), ""])
    linhas.extend(["Baseado no modelo A.3 de *Código em Dupla*, Ederson da Cruz (CC BY 4.0).", ""])
    gravar(destino, "\n".join(linhas))


def evidencia(args: argparse.Namespace) -> None:
    destino = args.destino / "docs" / "dupla" / "evidencias" / f"{args.id}.md"
    if destino.exists():
        raise ValueError(f"Arquivo já existe: {destino}")
    itens = args.item or []
    resultados = {"passou": "Passou", "falhou": "Falhou", "nao-executado": "Não executado"}
    for item in itens:
        if item[2] not in resultados:
            raise ValueError("Resultado inválido; use passou, falhou ou nao-executado.")
        if not item[0].strip() or not item[1].strip() or not item[3].strip():
            raise ValueError("Alegação, evidência e limitação não podem estar vazias.")
    linhas_evidencia = [
        f"| {texto(alegacao)} | {texto(fonte)} | Declarado: {resultados[resultado]} | {texto(limite)} |"
        for alegacao, fonte, resultado, limite in itens
    ] or ["| Pendente de decisão | Não coletada | Não verificado | Não informada |"]
    versao = "Não coletada"
    if args.git:
        try:
            resposta = subprocess.run(["git", "rev-parse", "--verify", "HEAD"], cwd=args.destino,
                                      capture_output=True, text=True, timeout=5, check=True)
            versao = texto(resposta.stdout)
        except (OSError, subprocess.SubprocessError):
            versao = "Não disponível: Git ausente, tempo esgotado ou diretório sem commit"
    conteudo = f"""# Dossiê de evidências: {args.id}

Data: {date.today().isoformat()}
Versão Git (coletada localmente): {versao}
Ambiente (informado): Pendente de decisão

| Alegação (informada) | Evidência e origem | Resultado | Limitação |
|---|---|---|---|
{chr(10).join(linhas_evidencia)}

## Riscos que podem contrariar as alegações

Pendente de decisão

## Independência das evidências

Não verificada

## Não verificado e motivo

Pendente de decisão

## Decisão e responsável

Pendente de decisão

## Acompanhamento e reversão

Pendente de decisão

Gerado a partir do modelo A.5 de *Código em Dupla*, Ederson da Cruz (CC BY 4.0).
As evidências e os resultados da tabela são declarações informadas pela pessoa. Este documento não executa testes nem comprova a correção da mudança.
"""
    gravar(destino, conteudo)


QUESTOES = [
    ("resultado", "O resultado esperado é observável?"),
    ("criterios", "Existem critérios de aceitação verificáveis?"),
    ("fontes", "As fontes de contexto e sua autoridade foram identificadas?"),
    ("regras", "As regras e restrições foram identificadas?"),
    ("escopo", "Os limites de arquivos e ações estão definidos?"),
    ("autonomia", "A autonomia e os pontos de aprovação foram definidos?"),
    ("evidencias", "As evidências exigidas foram definidas?"),
    ("reversao", "A reversão foi planejada ou sua não aplicação foi justificada?"),
]


def prontidao(args: argparse.Namespace) -> None:
    destino = args.destino / "docs" / "dupla" / "prontidao" / f"{args.id}.md"
    if destino.exists():
        raise ValueError(f"Arquivo já existe: {destino}")
    respostas = []
    for _, descricao in QUESTOES:
        if args.pendente or not sys.stdin.isatty():
            valor = "Não avaliado"
        else:
            while True:
                try:
                    entrada = input(f"{descricao} [s/n/?]: ").strip().lower()
                except EOFError:
                    entrada = "?"
                if entrada in ("s", "n", "?", ""):
                    break
                print("Responda s, n ou ?.")
            valor = {"s": "Sim", "n": "Não", "?": "Não avaliado", "": "Não avaliado"}[entrada]
        respostas.append((descricao, valor))
    linhas = [f"# Prontidão para delegação: {args.id}", "", f"Data: {date.today().isoformat()}",
              "", "| Pergunta | Resposta informada |", "|---|---|"]
    linhas.extend(f"| {q} | {a} |" for q, a in respostas)
    linhas += ["", "## Pontos pendentes", ""]
    pendentes = [q for q, a in respostas if a != "Sim"]
    linhas += [f"- [ ] {q}" for q in pendentes] if pendentes else ["Nenhum item indicado como pendente; revisão humana continua necessária."]
    linhas += ["", "As respostas são autodeclaradas; este questionário não aprova nem garante segurança.", ""]
    gravar(destino, "\n".join(linhas))


def decisao(args: argparse.Namespace) -> None:
    destino = args.destino / "docs" / "decisoes" / f"{args.id}.md"
    titulo = texto(args.titulo)
    conteudo = f"""# Decisão arquitetural: {titulo}

Data: {date.today().isoformat()}
Estado: Proposta
Responsável: Pendente de decisão

## Contexto e problema

Pendente de decisão

## Alternativas consideradas

Pendente de decisão

## Decisão e justificativa

Pendente de decisão

## Consequências e riscos

Pendente de decisão

## Evidências e critérios de revisão

Pendente de decisão

Este registro é uma proposta; sua criação não representa aprovação.
"""
    gravar(destino, conteudo)


def impacto(args: argparse.Namespace) -> None:
    origem = diretorio_modelos().joinpath("A09-registro-de-decisao-de-impacto.md")
    destino = args.destino / "docs" / "dupla" / "impactos" / f"{args.id}.md"
    if not origem.is_file():
        raise ValueError(f"Modelo A.9 não encontrado: {origem}")
    if destino.exists():
        raise ValueError(f"Arquivo já existe: {destino}")
    copiar_modelo(origem, destino)
    print("Preencha e revise o registro com as pessoas responsáveis.")


def artefatos(destino: Path, identificador: str) -> list[tuple[str, Path]]:
    base = destino / "docs" / "dupla"
    return [("Contrato", base / "tarefas" / f"{identificador}.md"),
            ("Prontidão", base / "prontidao" / f"{identificador}.md"),
            ("Dossiê", base / "evidencias" / f"{identificador}.md")]


def estado_artefatos(destino: Path, identificador: str) -> list[tuple[str, Path, str | None]]:
    resultado = []
    for nome, caminho in artefatos(destino, identificador):
        if caminho.is_file():
            resultado.append((nome, caminho, caminho.read_text(encoding="utf-8")))
        elif caminho.exists():
            raise ValueError(f"O caminho do artefato não é um arquivo: {caminho}")
        else:
            resultado.append((nome, caminho, None))
    return resultado


def situacao(conteudo: str | None) -> str:
    if conteudo is None:
        return "Não encontrado"
    marcadores = ("pendente de decisão", "não verificado", "não avaliado", "não informada", "não coletada", "não executado")
    if not conteudo.strip() or any(marcador in conteudo.casefold() for marcador in marcadores):
        return "Encontrado; revisar pendências sinalizadas"
    return "Encontrado; revisar conteúdo"


def status(args: argparse.Namespace) -> None:
    print(f"Artefatos da tarefa {args.id}:")
    for nome, caminho, conteudo in estado_artefatos(args.destino, args.id):
        print(f"- {nome}: {situacao(conteudo)} ({caminho})")
    print("A consulta de marcadores é limitada e não aprova o trabalho.")


def relatorio(args: argparse.Namespace) -> None:
    saida = args.destino / "docs" / "dupla" / "relatorios" / f"{args.id}.md"
    if saida.exists():
        raise ValueError(f"Arquivo já existe: {saida}")
    itens = estado_artefatos(args.destino, args.id)
    if all(conteudo is None for _, _, conteudo in itens):
        raise ValueError("Nenhum contrato, prontidão ou dossiê encontrado para esse identificador.")
    linhas = [f"# Relatório de entrega: {args.id}", "", f"Data: {date.today().isoformat()}", "",
              "Compilação local dos artefatos existentes. Conteúdo reproduzido como informado; revisar antes de compartilhar.", ""]
    for nome, caminho, conteudo in itens:
        linhas.extend([f"## {nome}", "", f"Fonte: `{caminho.name}`", ""])
        if conteudo is None:
            linhas.extend(["Não encontrado.", ""])
        else:
            linhas.extend([f"> {linha}" if linha else ">" for linha in conteudo.splitlines()])
            linhas.append("")
    linhas.extend(["A geração deste relatório não executa testes, não valida resultados e não representa aprovação.", ""])
    gravar(saida, "\n".join(linhas))


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="python -m dupla_cli", description="Ferramentas locais do Método DUPLA")
    sub = p.add_subparsers(dest="comando", required=True)
    init = sub.add_parser("iniciar", help="Copiar os modelos para um projeto")
    init.add_argument("--destino", type=Path, default=Path.cwd(), help="Raiz do projeto de destino")
    init.add_argument("--previa", action="store_true", help="Mostrar os arquivos sem criá-los")
    init.set_defaults(func=iniciar)
    task = sub.add_parser("contrato", help="Criar contrato de tarefa")
    task.add_argument("id", type=identificador)
    task.add_argument("--destino", type=Path, default=Path.cwd())
    for opt in ("objetivo", "escopo", "fora", "fontes", "invariantes", "autonomia", "orcamento", "validacoes", "parada", "entregaveis", "perguntas"):
        task.add_argument("--" + opt)
    task.set_defaults(func=contrato)
    ev = sub.add_parser("evidencias", help="Criar dossiê de evidências")
    ev.add_argument("id", type=identificador)
    ev.add_argument("--destino", type=Path, default=Path.cwd())
    ev.add_argument("--git", action="store_true", help="Coletar apenas o commit HEAD local")
    ev.add_argument("--item", action="append", nargs=4, metavar=("ALEGACAO", "EVIDENCIA", "RESULTADO", "LIMITACAO"),
                    help="Registrar item declarado; resultado: passou, falhou ou nao-executado. Pode ser repetido.")
    ev.set_defaults(func=evidencia)
    pron = sub.add_parser("prontidao", help="Avaliar lacunas antes da delegação")
    pron.add_argument("id", type=identificador)
    pron.add_argument("--destino", type=Path, default=Path.cwd())
    pron.add_argument("--pendente", action="store_true", help="Gerar perguntas sem interação")
    pron.set_defaults(func=prontidao)
    dec = sub.add_parser("decisao", help="Criar registro de decisão arquitetural")
    dec.add_argument("id", type=identificador)
    dec.add_argument("--titulo", required=True)
    dec.add_argument("--destino", type=Path, default=Path.cwd())
    dec.set_defaults(func=decisao)
    imp = sub.add_parser("impacto", help="Copiar o modelo de decisão de impacto A.9")
    imp.add_argument("id", type=identificador)
    imp.add_argument("--destino", type=Path, default=Path.cwd())
    imp.set_defaults(func=impacto)
    for nome, funcao, ajuda in (("status", status, "Consultar artefatos de uma tarefa"),
                                ("relatorio", relatorio, "Compilar artefatos em Markdown")):
        comando = sub.add_parser(nome, help=ajuda)
        comando.add_argument("id", type=identificador)
        comando.add_argument("--destino", type=Path, default=Path.cwd())
        comando.set_defaults(func=funcao)
    return p


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    try:
        args.func(args)
        return 0
    except (OSError, ValueError) as exc:
        print(f"Erro: {exc}", file=sys.stderr)
        return 1
