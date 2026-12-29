# Preparação de distribuição da DUPLA CLI

Este documento prepara a distribuição `codigo-em-dupla-cli`, versão `0.1.0`. Ele não publica o pacote nem cria contas, tokens, ambientes de publicação ou permissões externas.

## Conteúdo e metadados

- O comando instalado é `dupla`; requer Python 3.10 ou superior e não possui dependências externas em tempo de execução.
- O pacote inclui a CLI e os modelos em Markdown. Não inclui o texto do livro em PDF ou EPUB.
- O texto da página do pacote está em `PYPI_README.md`; links do projeto e informações do autor estão em `pyproject.toml`.
- A licença atual do repositório é mantida em `LICENSE`. Antes da publicação, o responsável deve confirmar se essa licença é a desejada também para o código. Alterações de licença exigem decisão do titular e revisão das condições dos materiais já distribuídos.

## Construir e conferir

Na raiz de uma cópia limpa do repositório, use um ambiente virtual com acesso ao índice de pacotes para instalar as ferramentas de construção. No Windows, os comandos devem usar o Python do ambiente virtual correspondente.

```bash
python -m pip install build twine
python -m build
python -m twine check dist/*
```

A construção cria um wheel e uma distribuição de código-fonte em `dist/`. Antes de qualquer envio, revise os metadados, a versão, a licença, os arquivos incluídos e os resultados dos testes. O nome precisa ser conferido novamente no índice no momento da publicação; uma consulta anterior não o reserva.

Para executar o teste de distribuição em ambiente limpo, no PowerShell use `$env:DUPLA_TESTAR_DISTRIBUICAO = '1'` e depois `python -m unittest discover -s tests -p test_distribuicao.py -v`. Em shells Unix:

```bash
DUPLA_TESTAR_DISTRIBUICAO=1 python -m unittest discover -s tests -p test_distribuicao.py -v
```

O teste cria diretórios e ambientes virtuais temporários, instala `build` e `twine`, gera wheel e sdist, verifica os metadados com `twine check` e instala cada artefato em um ambiente separado. O processo pode baixar dependências de construção; não envia os artefatos a nenhum índice.

## Publicação futura

A publicação no TestPyPI ou no PyPI exige uma decisão separada, uma conta e a configuração do método de autenticação escolhido. Considere primeiro validar a distribuição no TestPyPI e, posteriormente, a publicação no PyPI. Em qualquer fluxo automatizado, revise as permissões e configure o publicador somente com autorização do titular.

Referências: [guia oficial de empacotamento Python](https://packaging.python.org/en/latest/tutorials/packaging-projects/) e [documentação de Trusted Publishing do PyPI](https://docs.pypi.org/trusted-publishers/using-a-publisher/).
