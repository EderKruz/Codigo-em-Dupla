# Aplique o Método DUPLA à primeira tarefa

Este percurso usa um projeto fictício e a DUPLA CLI. Os comandos criam documentos; a equipe continua responsável pelas regras, pela revisão e pela decisão de entrega.

## Antes de começar

Tenha Python 3.10 ou superior instalado e escolha um diretório de projeto, representado neste guia por `./meu-projeto`. Para os primeiros testes, use um diretório de prática e dados fictícios. A instalação pelo PyPI não exige clonar o repositório.

Crie e ative um ambiente virtual e instale a CLI:

**Windows — PowerShell:**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install codigo-em-dupla-cli
dupla --help
```

Se o comando `py` não estiver disponível, use um Python 3.10 ou superior instalado no computador. Se a política do PowerShell impedir a ativação, consulte a [documentação de ambientes virtuais do Python](https://docs.python.org/3/library/venv.html#how-venvs-work).

**Linux e macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install codigo-em-dupla-cli
dupla --help
```

Mantenha o ambiente ativo enquanto executar os exemplos e use aspas em caminhos com espaços. A instalação requer acesso ao PyPI; depois de instalada, a CLI funciona localmente. Para executar a partir do código-fonte ou criar um arquivo portátil, consulte o [guia da CLI](dupla_cli/README.md).

## 1. Prepare o contexto

Imagine a solicitação: “Permitir que uma pessoa altere o telefone cadastrado”. Identifique quem é afetado, as regras de autenticação e recuperação, as integrações e as decisões ainda abertas.

Confira os arquivos que serão criados e, depois, crie-os:

```bash
dupla iniciar --destino "./meu-projeto" --previa
dupla iniciar --destino "./meu-projeto"
```

Edite `docs/dupla/enquadramento.md` e `docs/dupla/contexto.md`. Os modelos são pontos de partida, não evidência de que as informações já foram verificadas.

## 2. Estabeleça o contrato

```bash
dupla contrato telefone-01 --destino "./meu-projeto"
```

Responda às perguntas sobre objetivo, escopo, regras, autonomia, validações e condições de parada. Se não souber uma resposta, deixe-a pendente e defina quem pode decidir. Revise o contrato gerado em `docs/dupla/tarefas/telefone-01.md` antes de delegar.

## 3. Confira a prontidão

```bash
dupla prontidao telefone-01 --destino "./meu-projeto"
```

O questionário registra suas respostas e lista os pontos que precisam de atenção. Ele não aprova o trabalho automaticamente.

## 4. Execute e reúna evidências

Depois de definir as regras e autorizar a execução, acompanhe as alterações e faça as verificações apropriadas. Para registrar uma evidência **já verificada por você**, por exemplo:

```bash
dupla evidencias telefone-01 --destino "./meu-projeto" --item "Conta de outra pessoa não é alterada" "Teste de autorização em ambiente de teste" passou "Dados simulados"
```

Repita `--item` para outras alegações. Os resultados aceitos são `passou`, `falhou` e `nao-executado`. A CLI registra o resultado como declarado; ela não executa o teste. Com `--git`, também tenta registrar o commit HEAD do projeto de destino, quando disponível.

## 5. Revise e prepare a entrega

```bash
dupla status telefone-01 --destino "./meu-projeto"
dupla relatorio telefone-01 --destino "./meu-projeto"
```

O status aponta presença dos documentos e alguns marcadores textuais; não interpreta o mérito das respostas. O relatório compila os arquivos encontrados em `docs/dupla/relatorios/telefone-01.md`. Revise o conteúdo e possíveis dados sensíveis antes de compartilhá-lo. A decisão de aceitar ou publicar continua com a pessoa responsável.

Para acompanhar um cenário e suas limitações, consulte o [exemplo de alteração de telefone](exemplos/alteracao-telefone/README.md). O [laboratório](laboratorio/README.md) oferece exercícios adicionais de revisão.
