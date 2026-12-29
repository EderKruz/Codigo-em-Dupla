# DUPLA CLI

Ferramenta local para criar artefatos do Método DUPLA a partir dos modelos de *Código em Dupla*, de Ederson da Cruz. A CLI é um apoio à equipe: os arquivos gerados não aprovam tarefas nem comprovam correção.

## Requisitos e execução

Python 3.10 ou superior. Não há dependências externas em tempo de execução. Você pode instalá-la pelo PyPI, executá-la na raiz de uma cópia do repositório, instalá-la a partir do código-fonte ou criar um arquivo portátil, conforme as seções abaixo.

No Windows, se `python` não estiver disponível, use `py` no lugar. Para destinos com espaços, use aspas. Os exemplos abaixo usam `./meu-projeto` como diretório de destino, previamente existente.

```bash
python -m dupla_cli --help
python -m dupla_cli iniciar --destino ./meu-projeto --previa
python -m dupla_cli iniciar --destino ./meu-projeto
python -m dupla_cli contrato tarefa-01 --destino ./meu-projeto
python -m dupla_cli prontidao tarefa-01 --destino ./meu-projeto
python -m dupla_cli evidencias tarefa-01 --destino ./meu-projeto --git
python -m dupla_cli decisao 0001-banco --titulo "Escolha do banco" --destino ./meu-projeto
python -m dupla_cli impacto analise-01 --destino ./meu-projeto
python -m dupla_cli status tarefa-01 --destino ./meu-projeto
python -m dupla_cli relatorio tarefa-01 --destino ./meu-projeto
```

O inicializador copia A.1, A.2, A.3 e A.5 para `docs/dupla/`, sem preencher ou alterar seu conteúdo. Na prévia, apenas lista os destinos. Se algum arquivo já existir, nenhum dos modelos é copiado. Se ocorrer uma falha de gravação durante a cópia, arquivos criados antes da falha podem permanecer e deverão ser revisados.

O contrato faz perguntas no terminal. Em execução sem terminal, campos não informados ficam como **Pendente de decisão**. Para automatizar, use opções como `--objetivo` e `--escopo`; consulte `python -m dupla_cli contrato --help` para a lista. O avaliador registra respostas declaradas, não gera pontuação e pode produzir um formulário em branco com `--pendente`.

O dossiê registra campos pendentes. `--git` consulta apenas o commit HEAD local com `git rev-parse`; não coleta diff, executa testes ou acessa a rede. Se o Git ou um commit não estiverem disponíveis, o documento informa isso. O registro arquitetural começa em estado de proposta.

Para incluir alegações e evidências informadas pela pessoa, acrescente um ou mais itens:

```bash
python -m dupla_cli evidencias tarefa-02 --destino ./meu-projeto --item "A conta de outra pessoa está protegida" "Teste de autorização" passou "Dados simulados"
```

Cada `--item` recebe alegação, evidência, resultado (`passou`, `falhou` ou `nao-executado`) e limitação, nessa ordem. Repita `--item` para mais linhas. Os resultados são declarações: a CLI não os confirma nem executa os testes.

O comando `impacto` copia o modelo A.9 da Tabela 37 para `docs/dupla/impactos/`. Preencha os campos de decisão, pessoas afetadas, alternativas, dados, distribuição de erros, proteções, evidências, autoridade e validade com as pessoas responsáveis. O arquivo gerado não constitui uma aprovação.

`status` informa se contrato, prontidão e dossiê existem para o identificador e procura alguns marcadores de pendência. A busca é textual e pode não identificar todas as pendências; não verifica a qualidade dos documentos. `relatorio` reúne o conteúdo dos três arquivos em Markdown; ausências são indicadas. Revise os dados antes de compartilhar. Ele não modifica os artefatos nem envia informações.

## Instalação pelo PyPI

Com um ambiente virtual ativo, instale a versão publicada e confira os comandos:

```bash
python -m pip install codigo-em-dupla-cli
dupla --help
```

O [guia de início rápido](../GUIA_INICIO_RAPIDO.md) mostra como criar e ativar o ambiente no Windows, Linux e macOS. Para atualizar uma instalação feita pelo PyPI, execute `python -m pip install --upgrade codigo-em-dupla-cli` no ambiente ativo.

## Arquivo portátil

Na raiz da cópia do repositório, gere um arquivo `.pyz` com os modelos necessários e a licença:

```bash
python -m dupla_cli.empacotar --saida ./dupla.pyz
python ./dupla.pyz --help
```

Depois, copie `dupla.pyz` para outro diretório e execute `python CAMINHO/dupla.pyz iniciar --destino CAMINHO/DO/PROJETO`. O arquivo portátil funciona sem a pasta do repositório e não precisa de dependências externas, mas continua exigindo Python 3.10 ou superior. Ele contém uma cópia dos modelos da versão usada ao gerá-lo; para receber atualizações, gere outro arquivo. Não é uma instalação via `pip` nem um pacote publicado em um índice. A criação não sobrescreve um arquivo existente.

Todos os comandos preservam arquivos existentes; escolha outro identificador se o destino já existir. Identificadores aceitam letras sem acento, números, hífen e sublinhado. A ferramenta cria diretórios de destino necessários e não instala skills, altera configurações ou executa comandos informados no contrato.

## Instalação local

Na raiz de uma cópia completa do repositório, crie um ambiente virtual e instale a CLI nele. Não é necessário ativar o ambiente para executar os comandos abaixo.

**Windows — PowerShell:**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install .
.\.venv\Scripts\dupla.exe --help
```

**Linux e macOS:**

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install .
./.venv/bin/dupla --help
```

Se preferir ativar o ambiente virtual, siga as instruções da [documentação do Python](https://docs.python.org/3/library/venv.html#how-venvs-work). Com o ambiente ativo, o comando `dupla` pode ser usado diretamente.

O `pip` poderá precisar acessar um índice de pacotes para obter o setuptools usado na construção. A instalação da CLI não exige dependências externas em tempo de execução. Os modelos são incluídos no pacote e preservam sua atribuição e licença. Após a instalação, use `dupla` em qualquer diretório com o ambiente virtual ativo:

```bash
dupla iniciar --destino "./meu-projeto" --previa
dupla contrato tarefa-01 --destino "./meu-projeto"
```

Os comandos `python -m dupla_cli` continuam disponíveis. Para atualizar uma instalação feita a partir do código-fonte, obtenha a nova versão do repositório e repita a instalação. Essa instalação local não publica o projeto em um índice nem disponibiliza automaticamente novas versões.

## Testes

Na raiz do repositório:

```bash
python -m unittest discover -s tests -v
```

O teste de instalação é opcional porque cria um ambiente virtual e o `pip` pode precisar baixar o setuptools. Ele constrói o pacote a partir de uma cópia temporária dos arquivos necessários, sem gerar artefatos de construção no repositório. No PowerShell, execute `$env:DUPLA_TESTAR_INSTALACAO = '1'` e, em seguida, `python -m unittest discover -s tests -p test_instalacao.py -v`. Em shells Unix, execute `DUPLA_TESTAR_INSTALACAO=1 python -m unittest discover -s tests -p test_instalacao.py -v`.

Os modelos são distribuídos sob a licença informada no `LICENSE` da raiz; os arquivos copiados preservam a atribuição original. O código segue a licença do repositório nesta versão.
