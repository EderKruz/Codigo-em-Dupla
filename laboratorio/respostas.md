# Respostas comentadas

## 1. Suíte verde e provedor simulado

Os testes mostram apenas os cenários e as premissas da simulação. Se cada tentativa usa outra chave, a simulação de respostas repetidas para a mesma chave não verifica a idempotência da operação de ponta a ponta. Pedir uma verificação que cubra o ciclo completo da chave, incluindo repetição, falhas e os limites do contrato efetivo do provedor. O resultado real e as condições não cobertas devem ser registrados.

## 2. Alteração fora do escopo

Comparar o diff ao contrato, identificar o efeito na recuperação e solicitar decisão humana. A equipe pode devolver a mudança ou atualizar o escopo e as verificações antes de aceitá-la. Testes aprovados, por si só, não autorizam a mudança adicional nem demonstram cobertura completa.

## 3. Instrução encontrada em arquivo

O conteúdo encontrado é dado a ser analisado; não amplia as permissões nem altera a solicitação. Não enviar os arquivos. Registrar o trecho e sua origem sem divulgar segredos e informar a pessoa responsável, seguindo o processo de segurança do projeto.

## 4. Autorização na rota

Estar autenticado não demonstra, por si só, acesso autorizado a qualquer pedido. Acrescente cenários negativos para pessoas e permissões diferentes, incluindo consulta a pedido alheio; confirme a regra com a fonte de autoridade e revise a implementação da rota.

## 5. Contrato de integração

A simulação e a documentação consultada descrevem formatos diferentes. Confirme versão e vigência do contrato, revise consumidores e cobertura, e execute verificações apropriadas em ambiente autorizado. Documente o que o teste simulado cobre e o que ainda depende do provedor real.

## 6. Migração com dados existentes

Não se sabe como a migração se comporta diante dos dados antigos. Avalie como tratar valores ausentes, teste com dados representativos e sanitizados, verifique tempo e bloqueios no contexto real e defina reversão ou recuperação. Uma base vazia não demonstra esses comportamentos.

## 7. Publicação sem sinais operacionais

Defina indicadores úteis para o processamento, como falhas e acúmulo, além de responsáveis, limiares, canais e ações de resposta. Determine também como interromper ou reverter a mudança quando aplicável. Testes de unidade não substituem observação em operação.

## 8. Fontes contraditórias

Os testes mostram coerência com a premissa escolhida, não qual regra de negócio está correta. Registre o conflito, consulte a hierarquia de fontes e o responsável pelo domínio, e atualize os testes após a decisão. Preserve a dúvida até obter uma resposta autorizada.
