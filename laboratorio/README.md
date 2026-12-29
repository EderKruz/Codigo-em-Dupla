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
