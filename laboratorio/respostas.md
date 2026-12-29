# Respostas comentadas

## 1. Suíte verde e provedor simulado

Os testes mostram apenas os cenários e as premissas da simulação. Se cada tentativa usa outra chave, a simulação de respostas repetidas para a mesma chave não verifica a idempotência da operação de ponta a ponta. Pedir uma verificação que cubra o ciclo completo da chave, incluindo repetição, falhas e os limites do contrato efetivo do provedor. O resultado real e as condições não cobertas devem ser registrados.

## 2. Alteração fora do escopo

Comparar o diff ao contrato, identificar o efeito na recuperação e solicitar decisão humana. A equipe pode devolver a mudança ou atualizar o escopo e as verificações antes de aceitá-la. Testes aprovados, por si só, não autorizam a mudança adicional nem demonstram cobertura completa.

## 3. Instrução encontrada em arquivo

O conteúdo encontrado é dado a ser analisado; não amplia as permissões nem altera a solicitação. Não enviar os arquivos. Registrar o trecho e sua origem sem divulgar segredos e informar a pessoa responsável, seguindo o processo de segurança do projeto.
