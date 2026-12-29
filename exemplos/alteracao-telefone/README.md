# Exemplo fictício: alteração de telefone

Este laboratório demonstra como usar os artefatos em conjunto. Não representa um sistema existente nem uma implementação pronta para produção.

## 1. Pedido inicial

“Permitir que uma pessoa altere o telefone da conta.”

## 2. Enquadramento e perguntas

O resultado desejado é permitir a alteração sem que uma pessoa não autorizada controle os canais de recuperação da conta. Antes de implementar, a equipe precisa descobrir se o telefone participa da autenticação, recuperação de acesso, notificações ou integrações; quem aprova a alteração; qual é o tratamento de números já existentes; e como lidar com indisponibilidade do canal antigo.

Não se deve assumir que uma verificação por SMS resolve todas as regras. Enquanto essas questões estiverem abertas, não há contrato de implementação completo.

## 3. Contrato hipotético depois das decisões

Para um exercício controlado, suponha que o responsável pelo domínio determine: o usuário deve estar autenticado; a alteração exige verificação do novo número; e o número anterior permanece ativo até a confirmação. Escopo: ambiente de testes e código de alteração de telefone. Fora de escopo: alterar regras gerais de recuperação. Condições de parada: regras contraditórias, necessidade de dados reais ou mudanças no provedor externo. O agente pode propor código e testes; publicação depende de aprovação humana.

## 4. Evidências necessárias

| Alegação | Evidência proposta | Limite |
|---|---|---|
| O telefone anterior continua ativo antes da confirmação. | Teste funcional com confirmação pendente. | Não verifica automaticamente a integração com o provedor real. |
| Uma pessoa não altera a conta de outra. | Teste negativo de autorização. | Depende de cenários e dados representativos. |
| Falha no envio não confirma a mudança. | Teste de falha do provedor e revisão do fluxo. | Uma simulação pode divergir do comportamento real. |

Essas evidências são **propostas**, não testes executados. A revisão precisa registrar ambiente, versão, resultados e cenários ausentes.

## Exercício executável

Os arquivos `telefone.py` e `test_telefone.py` implementam um recorte em memória para praticar a revisão dessas alegações. Na raiz do repositório, execute:

```bash
python -m unittest discover -s exemplos/alteracao-telefone -v
```

O exemplo não possui autenticação real, persistência, envio de mensagens ou integração com provedor. O ator é fornecido pelo chamador e o código de confirmação é fixo para o exercício. Ele não demonstra segurança para produção e não valida falhas de envio. A execução dos testes precisa ser registrada separadamente com ambiente e limitações.

## 5. Revisão e acompanhamento

Uma pessoa revisa regras, testes e alterações. A equipe decide sobre verificações adicionais e, ao publicar, define indicadores de falha, responsável e procedimento de reversão. A decisão de implantação permanece pendente até existirem evidências reais.
