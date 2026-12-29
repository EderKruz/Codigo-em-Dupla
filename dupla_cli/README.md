# DUPLA CLI

Ferramenta local para criar artefatos do Método DUPLA a partir dos modelos de *Código em Dupla*, de Ederson da Cruz. A CLI é um apoio à equipe: os arquivos gerados não aprovam tarefas nem comprovam correção.

## Requisitos e execução

Python 3.10 ou superior. Não há dependências externas em tempo de execução. Baixe ou clone o repositório completo e execute os comandos na sua raiz; a CLI usa os modelos originais da pasta `modelos/`. Também é possível criar um arquivo portátil, conforme a seção abaixo.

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

## Arquivo portátil

Na raiz da cópia do repositório, gere um arquivo `.pyz` com os modelos necessários e a licença:

```bash
python -m dupla_cli.empacotar --saida ./dupla.pyz
python ./dupla.pyz --help
```

Depois, copie `dupla.pyz` para outro diretório e execute `python CAMINHO/dupla.pyz iniciar --destino CAMINHO/DO/PROJETO`. O arquivo portátil funciona sem a pasta do repositório e não precisa de dependências externas, mas continua exigindo Python 3.10 ou superior. Ele contém uma cópia dos modelos da versão usada ao gerá-lo; para receber atualizações, gere outro arquivo. Não é uma instalação via `pip` nem um pacote publicado em um índice. A criação não sobrescreve um arquivo existente.

Todos os comandos preservam arquivos existentes; escolha outro identificador se o destino já existir. Identificadores aceitam letras sem acento, números, hífen e sublinhado. A ferramenta cria diretórios de destino necessários e não instala skills, altera configurações ou executa comandos informados no contrato.

## Testes

Na raiz do repositório:

```bash
python -m unittest discover -s tests -v
```

Os modelos são distribuídos sob a licença informada no `LICENSE` da raiz; os arquivos copiados preservam a atribuição original. O código segue a licença do repositório nesta versão.
