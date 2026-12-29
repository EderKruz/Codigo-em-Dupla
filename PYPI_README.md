# Código em Dupla — DUPLA CLI

Ferramenta local para aplicar o Método DUPLA em projetos de software com apoio de agentes de inteligência artificial. A CLI acompanha o livro **Código em Dupla: Engenharia de Software com Agentes de IA**, de Ederson da Cruz.

A ferramenta ajuda a organizar contexto, contratos e evidências. Os arquivos gerados devem ser revisados pela equipe: eles não aprovam uma mudança, não executam testes e não comprovam que o software está correto.

## Requisitos e instalação

Python 3.10 ou superior. A CLI não possui dependências externas em tempo de execução. Após a publicação do pacote no PyPI, a instalação poderá ser feita em um ambiente virtual com:

```bash
python -m pip install codigo-em-dupla-cli
dupla --help
```

Até a publicação, siga as [instruções de instalação a partir do repositório](https://github.com/EderKruz/Codigo-em-Dupla/blob/main/dupla_cli/README.md#instalação-local).

## Uso

Com o ambiente virtual ativo, escolha o caminho do seu projeto e execute:

```bash
dupla iniciar --destino ./meu-projeto --previa
dupla iniciar --destino ./meu-projeto
dupla contrato tarefa-01 --destino ./meu-projeto
dupla prontidao tarefa-01 --destino ./meu-projeto
dupla evidencias tarefa-01 --destino ./meu-projeto
dupla status tarefa-01 --destino ./meu-projeto
dupla relatorio tarefa-01 --destino ./meu-projeto
```

Também há comandos para registrar decisões arquiteturais e copiar o modelo de decisão de impacto. Os modelos são incluídos na distribuição; a CLI preserva arquivos existentes. Nenhum dos comandos envia dados para serviços externos.

Consulte o [guia completo](https://github.com/EderKruz/Codigo-em-Dupla/blob/main/dupla_cli/README.md), o [início rápido](https://github.com/EderKruz/Codigo-em-Dupla/blob/main/GUIA_INICIO_RAPIDO.md) e o [laboratório de revisão](https://github.com/EderKruz/Codigo-em-Dupla/tree/main/laboratorio).

## Licença

O pacote segue a [licença do repositório](https://github.com/EderKruz/Codigo-em-Dupla/blob/main/LICENSE). Os modelos preservam a atribuição à obra. O texto do livro não está incluído no pacote.
