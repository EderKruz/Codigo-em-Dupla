# Aplique o Método DUPLA à primeira tarefa

Este percurso usa um projeto fictício e a DUPLA CLI. Os comandos criam documentos; a equipe continua responsável pelas regras, pela revisão e pela decisão de entrega.

## Antes de começar

Baixe ou clone o repositório e tenha Python 3.10 ou superior instalado. No terminal, entre na raiz da cópia do repositório. Escolha um diretório de projeto existente, aqui representado por `./meu-projeto`.

Em Windows, se `python` não estiver disponível, use `py`. Para caminhos com espaços, mantenha as aspas. Use dados fictícios nos primeiros testes.

Se preferir instalar a ferramenta em um ambiente virtual e usar o comando `dupla`, siga as [instruções de instalação](dupla_cli/README.md#instalação-local). Os exemplos deste guia usam `python -m dupla_cli` na raiz da cópia do repositório.

## 1. Prepare o contexto

Imagine a solicitação: “Permitir que uma pessoa altere o telefone cadastrado”. Identifique quem é afetado, as regras de autenticação e recuperação, as integrações e as decisões ainda abertas.

Confira os arquivos que serão criados e, depois, crie-os:

```bash
python -m dupla_cli iniciar --destino "./meu-projeto" --previa
python -m dupla_cli iniciar --destino "./meu-projeto"
```

Edite `docs/dupla/enquadramento.md` e `docs/dupla/contexto.md`. Os modelos são pontos de partida, não evidência de que as informações já foram verificadas.

## 2. Estabeleça o contrato

```bash
python -m dupla_cli contrato telefone-01 --destino "./meu-projeto"
```

Responda às perguntas sobre objetivo, escopo, regras, autonomia, validações e condições de parada. Se não souber uma resposta, deixe-a pendente e defina quem pode decidir. Revise o contrato gerado em `docs/dupla/tarefas/telefone-01.md` antes de delegar.

## 3. Confira a prontidão

```bash
python -m dupla_cli prontidao telefone-01 --destino "./meu-projeto"
```

O questionário registra suas respostas e lista os pontos que precisam de atenção. Ele não aprova o trabalho automaticamente.

## 4. Execute e reúna evidências

Depois de definir as regras e autorizar a execução, acompanhe as alterações e faça as verificações apropriadas. Para registrar uma evidência **já verificada por você**, por exemplo:

```bash
python -m dupla_cli evidencias telefone-01 --destino "./meu-projeto" --item "Conta de outra pessoa não é alterada" "Teste de autorização em ambiente de teste" passou "Dados simulados"
```

Repita `--item` para outras alegações. Os resultados aceitos são `passou`, `falhou` e `nao-executado`. A CLI registra o resultado como declarado; ela não executa o teste. Com `--git`, também tenta registrar o commit HEAD do projeto de destino, quando disponível.

## 5. Revise e prepare a entrega

```bash
python -m dupla_cli status telefone-01 --destino "./meu-projeto"
python -m dupla_cli relatorio telefone-01 --destino "./meu-projeto"
```

O status aponta presença dos documentos e alguns marcadores textuais; não interpreta o mérito das respostas. O relatório compila os arquivos encontrados em `docs/dupla/relatorios/telefone-01.md`. Revise o conteúdo e possíveis dados sensíveis antes de compartilhá-lo. A decisão de aceitar ou publicar continua com a pessoa responsável.

Para acompanhar um cenário e suas limitações, consulte o [exemplo de alteração de telefone](exemplos/alteracao-telefone/README.md). O [laboratório](laboratorio/README.md) oferece exercícios adicionais de revisão.
