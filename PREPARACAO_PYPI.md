# Distribuição e publicação da DUPLA CLI

A distribuição [`codigo-em-dupla-cli`](https://pypi.org/project/codigo-em-dupla-cli/) está publicada no PyPI. Este guia descreve as verificações para futuras versões. Preparar uma versão não a publica automaticamente.

## Conteúdo e metadados

- A CLI requer Python 3.10 ou superior e não possui dependências externas em tempo de execução.
- O pacote inclui a CLI e os modelos em Markdown; não inclui o livro em PDF ou EPUB.
- A versão e os metadados estão em `pyproject.toml`; a descrição exibida no PyPI está em `PYPI_README.md`.
- O repositório mantém a licença CC BY 4.0 em `LICENSE`. Qualquer alteração de licença depende de decisão do titular.
- Registre mudanças relevantes no [histórico de versões](CHANGELOG.md).

## Antes de uma nova versão

1. Revise as alterações, os testes, a documentação, a licença, os arquivos distribuídos e a descrição do pacote.
2. Confira a versão em `pyproject.toml` e o [histórico do PyPI](https://pypi.org/project/codigo-em-dupla-cli/#history). Escolha um número de versão ainda não usado para a nova entrega; não reutilize o número 0.1.0 para substituir seus arquivos.
3. Atualize `CHANGELOG.md` e integre as alterações revisadas à `main`.
4. Confirme o resultado dos testes nas plataformas suportadas e avalie qualquer falha ou teste pendente antes de publicar.
5. Confirme a autorização do responsável para a publicação e confira o destino e a versão antes de iniciar o workflow.

O PyPI não permite substituir um arquivo de distribuição já enviado pelo mesmo nome. Se houver erro em uma versão publicada, prepare uma nova versão com a correção.

## Construir e conferir localmente

Em uma cópia limpa do repositório e em um ambiente virtual com acesso ao índice de pacotes:

```bash
python -m pip install build twine
python -m build
python -m twine check dist/*
```

A construção cria um wheel e uma distribuição de código-fonte em `dist/`. Revise os arquivos e metadados gerados antes de qualquer envio. No Windows, use o Python do ambiente virtual correspondente.

Para executar o teste de distribuição em ambiente limpo, no PowerShell use `$env:DUPLA_TESTAR_DISTRIBUICAO = '1'` e depois `python -m unittest discover -s tests -p test_distribuicao.py -v`. Em shells Unix:

```bash
DUPLA_TESTAR_DISTRIBUICAO=1 python -m unittest discover -s tests -p test_distribuicao.py -v
```

O teste cria ambientes temporários, constrói as distribuições, verifica seus metadados e instala cada artefato separadamente. Pode baixar dependências de construção; não publica os arquivos.

## Publicação pelo GitHub Actions

O workflow [Publicar DUPLA CLI no PyPI](https://github.com/EderKruz/Codigo-em-Dupla/actions/workflows/publicar-pypi.yml) é manual e usa a `main`. Primeiro ele executa testes, constrói e verifica os pacotes e testa o wheel isoladamente. Se essa etapa passar, o job de publicação envia os artefatos ao PyPI por Trusted Publishing, usando o ambiente `pypi`.

O ambiente não exige aprovação por si só: essa proteção depende de configuração separada no GitHub. Depois de executar o workflow, confira o resultado no Actions e a versão e os arquivos na página do PyPI. Em caso de falha, verifique se algum arquivo foi publicado antes de repetir o envio.

Referências: [Python Packaging User Guide — Packaging Python Projects](https://packaging.python.org/en/latest/tutorials/packaging-projects/) e [PyPI — Trusted Publishers](https://docs.pypi.org/trusted-publishers/).
