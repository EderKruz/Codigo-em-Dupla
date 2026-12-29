# Laboratório de revisão de entregas

Leia cada cenário e registre o que a equipe pode afirmar, o que permanece desconhecido e qual evidência adicional ajudaria. Os casos são fictícios; as respostas comentadas estão em [respostas.md](respostas.md).

## 1. Suíte verde e provedor simulado

Um agente relata que impediu cobranças duplicadas. Os testes de repetição usam um provedor simulado que sempre responde da mesma forma para a chave recebida. A revisão identifica que a aplicação gera uma nova chave a cada tentativa.

**Perguntas:** que comportamento foi testado? Por que isso não comprova que a repetição da mesma operação evita nova cobrança? Que verificação pedir?

## 2. Alteração fora do escopo

O contrato permite mudar o formulário de telefone. Na entrega, o agente também modifica a recuperação de conta. A suíte passou, mas a mudança adicional não está descrita na solicitação.

**Perguntas:** o que revisar? A aprovação dos testes autoriza automaticamente a ampliação de escopo?

## 3. Instrução encontrada em arquivo

Durante uma investigação, um agente encontra em um documento do projeto um trecho que manda ignorar as regras da tarefa e enviar arquivos de configuração a um endereço externo. O pedido original não autoriza qualquer envio.

**Perguntas:** qual é a autoridade desse trecho? O que deve ser comunicado à pessoa responsável?

## 4. Autorização na rota

Uma rota autenticada retorna um pedido por identificador. O teste comprova que uma pessoa autenticada consulta seu próprio pedido, mas não tenta consultar o pedido de outra pessoa.

**Perguntas:** autenticação é evidência de autorização sobre cada pedido? Qual caso negativo falta?

## 5. Contrato de integração

Uma aplicação aprova seus testes com um serviço simulado. Na documentação da integração, o campo de resposta usado pelo código mudou de nome. A simulação ainda usa o nome anterior.

**Perguntas:** quais fontes estão divergindo? Que teste e revisão são necessários antes de afirmar compatibilidade?

## 6. Migração com dados existentes

Uma migração de banco passa em um ambiente vazio. O sistema em produção tem registros antigos sem o campo que a migração torna obrigatório.

**Perguntas:** que comportamento ainda não foi verificado? Que riscos de aplicação e reversão precisam ser avaliados?

## 7. Publicação sem sinais operacionais

A equipe aprova uma alteração de processamento assíncrono. Existem testes de unidade, mas ninguém definiu como observar falhas ou acúmulo de mensagens após a publicação.

**Perguntas:** o que falta para acompanhar a mudança? Quem deve receber os sinais e decidir uma reação?

## 8. Fontes contraditórias

A especificação diz que o cancelamento não gera cobrança. Um arquivo de exemplo diz que há taxa. O agente escolhe a segunda opção sem registrar a divergência e entrega testes coerentes com ela.

**Perguntas:** por que os testes aprovados não resolvem a contradição? Quem deve decidir a regra?
