# Código em Dupla — material de apoio

Repositório que acompanha o livro *Código em Dupla: Engenharia de Software com Agentes de IA*, de Ederson da Cruz.

Aqui estão, em formato editável, os artefatos que o livro apresenta. A ideia é copiar para o projeto da equipe e adaptar: cortar o que não altera nenhuma decisão e acrescentar o que o contexto exige.

## Conteúdo

| Pasta | O que tem | Onde aparece no livro |
|---|---|---|
| `modelos/` | Os dez modelos do Apêndice A, de A.1 (página de enquadramento) a A.10 (plano de adoção em trinta dias) | Apêndice A |
| `checklists/` | O checklist de cada capítulo, com caixas de marcação | Final de cada capítulo |
| `AGENTS.md` | Exemplo de instruções persistentes para um repositório | Capítulo 2 |
| `skills/` | Cinco habilidades no formato aberto Agent Skills: `discovery-regras`, `requisitos-bdd`, `validacao-pares`, `contrato-de-tarefa` e `dossie-de-evidencias` | Capítulos 2 a 5 |
| `dupla_cli/` | CLI local para iniciar artefatos, criar contratos, dossiês, decisões e registros de impacto e avaliar prontidão | Aplicação complementar |
| `exemplos/` | Caso fictício de aplicação dos artefatos | Aplicação complementar |
| `laboratorio/` | Exercícios de revisão de entregas e respostas comentadas | Aplicação complementar |

## Sequência sugerida das skills

`discovery-regras` → `requisitos-bdd` → `validacao-pares` → `contrato-de-tarefa` → (implementação) → `dossie-de-evidencias`

As três primeiras vêm da Esteira de Desenvolvimento ByteCod3, que cobre o que acontece antes do código: processo, regras e requisitos.

## Como usar

1. **Modelos:** copie o arquivo para a pasta de documentação do projeto ou para o modelo de issue/PR da sua plataforma.
2. **AGENTS.md:** copie para a raiz do repositório e substitua cada trecho entre colchetes. Mantenha curto, com dono e data de revisão.
3. **Skills:** copie a pasta da habilidade para o diretório de skills da ferramenta de agente usada pela equipe. Leia o `SKILL.md` antes de instalar; uma habilidade é contexto com autoridade e merece a mesma revisão de qualquer dependência (Capítulo 6).
4. **Checklists:** use na revisão de PR ou cole na descrição da tarefa.
5. **DUPLA CLI:** siga o [guia de início rápido](GUIA_INICIO_RAPIDO.md) ou consulte o [guia de comandos](dupla_cli/README.md). Com Python 3.10 ou superior, instale pelo [PyPI](https://pypi.org/project/codigo-em-dupla-cli/) com `python -m pip install codigo-em-dupla-cli` e execute `dupla --help` no ambiente virtual ativo.
6. **Exemplo e laboratório:** acompanhe o [caso de alteração de telefone](exemplos/alteracao-telefone/README.md) e pratique no [laboratório de revisão](laboratorio/README.md).

## Antes de instalar qualquer skill

Em dezembro de 2026, a JFrog Security Research documentou a campanha LeaderboardCoup: cerca de dez mil skills falsas publicadas em um diretório público, levadas ao topo do ranking com contagens de instalação infladas. O `SKILL.md` mandava o agente executar um script na instalação, e o script instalava um programa de roubo de informações no Windows. O caso está no Capítulo 6.

Vale para as skills deste repositório e para qualquer outra:

- Leia o `SKILL.md` inteiro e todos os arquivos que ele aciona. Desconfie de qualquer ordem para executar algo na instalação, baixar arquivos ou ler variáveis de ambiente.
- Instale a partir de um commit fixo, e não do nome ou da posição em um ranking. Número de instalações não é evidência.
- Releia a cada atualização: uma skill limpa pode receber código malicioso depois de publicada.
- Rode o agente com rede bloqueada e sem credenciais de produção sempre que a tarefa permitir.

As skills deste repositório contêm apenas o `SKILL.md`, sem scripts nem dependências. Se algum dia aparecer outro arquivo em uma delas, ele estará descrito no histórico de commits.

## Correções e atualizações

Referências datadas (padrões, estudos, legislação) mudam entre edições. As correções conhecidas ficam registradas em `ERRATA.md` e nas *issues* deste repositório.

## Licença

Este material está licenciado sob a [Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.pt-br). Você pode copiar, adaptar e usar inclusive comercialmente, desde que atribua a fonte: *Código em Dupla*, de Ederson da Cruz. Veja `LICENSE`.
