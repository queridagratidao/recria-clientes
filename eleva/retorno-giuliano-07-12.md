# Retorno — Pontos pendentes e documentos enviados
**Agência Recria - Marketing, 07/12/2026**

---

## 1. Correção do acionador CliqueTesteGratis (Tag Manager)

Identificado o problema: a tag "Clique - Começar teste grátis" (GTM-TPTQTWJK) só disparava quando o link clicado continha `portal.elevags.com.br/entrar`. Os botões do site passaram a apontar só para `portal.elevags.com.br` (sem `/entrar`), então a tag parou de disparar desde 03/12.

Corrigido direto no Tag Manager (conta Eleva, login `eleva.gs@gmail.com`):

- Condição ajustada para: Click URL contém `portal.elevags.com.br`, e não contém `privacidade`, e não contém `termos` (para não contar clique nos links de Política de Privacidade e Termos de Uso).
- Publicado como Versão 3, em 07/12/2026 às 18h03.
- Teste feito logo em seguida: clique no botão em aba anônima abriu `portal.elevags.com.br/entrar` normalmente.

## 2. Logo quadrado da Eleva no Google Ads

Sobre o pedido de subir um logo quadrado da Eleva, caso o nome da empresa seja aprovado no Google Ads: a conta já veio configurada de uma agência anterior, a Amanda não subiu o logo atual (que é a letra "á" de Área Comum). Fica a pergunta: vocês querem que a gente faça essa troca, ou prefere que o seu Claude faça direto por lá, já que ele tem acesso via extensão à conta do Google Ads?

## 3. Disparo Nextags — cliques e alerta de spam

A plataforma atualizou e agora o clique no link do disparo só aparece dentro do Gerenciador da Meta, não mais no painel da Nextags. Conferindo direto na Meta: dos envios, **215 cliques, taxa de 11,58%**.

Sobre o alerta de spam: não foi bloqueio nem suspensão da conta, só um aviso. Quando um número dispara para uma base grande de uma vez, uma parte das pessoas que não esperava a mensagem acaba bloqueando ou denunciando o número. Em volume, num período curto, isso faz a Meta identificar o padrão e emitir o alerta automaticamente.

**Encaminhamento**: dividir os próximos disparos em grupos menores (até 300-500 pessoas por vez), em vez de toda a base de uma vez, reduzindo o risco de um novo alerta.

**Observação**: por questão de sigilo (LGPD), a Meta não informa quem denunciou nem quantas pessoas denunciaram o número. Então não temos como saber, dos 1000 e pouco contatos do disparo, quantos de fato denunciaram, só sabemos que teve gente que não gostou de ter recebido a mensagem.

**Atualização sobre a cobrança duplicada**: entrei em contato com o suporte da Nextags e fui a fundo nisso. O que descobri: teve sim duplicidade de envio, algumas das 1035 pessoas receberam a mesma mensagem mais de uma vez, e foi por isso que a cobrança veio maior (6 lançamentos de R$85,38 no cartão, 4x em 02/12 e 2x em 03/12, total R$512,28).

Entrei em contato com o suporte na terça de manhã, logo que percebi a duplicidade de pagamento. Eles confirmaram que teve envio duplicado de algumas mensagens, só que, pelo que eu configurei, não disparei duas vezes, e a Nextags também diz que o erro não foi da ferramenta deles. Então ficou um "empurra-empurra": eu não disparei duplicado, e eles dizem que a plataforma não falhou. Mas o fato é que algumas pessoas receberam a mensagem 2 vezes, e isso gerou a cobrança a mais. Nunca tinha acontecido isso com a Nextags antes.

Estou cobrando deles qual foi o gatilho real e se existe alguma proteção para isso não se repetir. Também já perguntei se, caso não resolvam, faz sentido pausar e migrar para outra plataforma. Assim que tiver retorno deles, te aviso.

**Sobre o próximo disparo**: com base no que vimos, a sugestão é não mandar para toda a base de uma vez, e sim em grupos de no máximo 200-300 contatos por envio, já excluindo quem já se cadastrou (lista do item 4).

Já descontando da base de 1035 os 6 contatos que já se cadastraram e estão na lista do Nextags (item 4, independente do canal que apareceu no alerta), restam **1029 contatos** para esse disparo. A mensagem enviada é a mesma que já estava programada para o dia 09/12, só muda a divisão de quem recebe em cada período. Proposta de distribuição ao longo da semana:

| Dia | Horário | Quantidade |
|---|---|---|
| Quarta (09/12) | 9h | 172 |
| Quarta (09/12) | 19h | 200 |
| Quinta (10/12) | 9h | 129 |
| Quinta (10/12) | 19h | 200 |
| Sexta (11/12) | 9h | 200 |
| Sexta (11/12) | 18h30 | 128 |

**Mensagem que as pessoas vão receber** (já aprovada pela Meta, mesma do planejamento do Giu):

![Card do disparo wa01](assets/wa01-card-original.png)

> Olá, {{first_name}}
>
> Aqui é da Eleva. 👋
>
> Você sabe quantas obrigações legais o seu condomínio tem?
>
> O Código Civil (art. 1.348) entrega ao síndico a conservação das partes comuns e o seguro do prédio. Se algo falha por omissão, o síndico pode responder civil e até criminalmente.
>
> No Área Comum, as obrigações do seu prédio já vêm prontas, e o portal avisa antes de cada prazo.
>
> Teste 30 dias grátis. 👇
>
> Saiba mais (o botão leva direto para o Área Comum)

Na sexta, o envio da noite é adiantado para 18h30 (em vez de 19h), já que mais tarde o pessoal desliga do trabalho e não costuma prestar atenção em mensagem.

Isso reduz ainda mais o volume por período, diminuindo o risco de denúncias em sequência.

Giu, o que acha dessas sugestões? Tem alguma outra divisão que prefere?

## 5. Nova mensagem — convite para a comunidade no WhatsApp

Amanda vai cadastrar amanhã de manhã, para aprovação da Meta, a mensagem de convite para comunidade gratuita no WhatsApp. Segue a sugestão de texto (curto, direto) e a arte quadrada para aprovação:

> Olá, Nome,
>
> Aqui é da Eleva. 👋
>
> Passando para te convidar para participar da nossa comunidade no WhatsApp para síndicos, criada pelo nosso fundador, Giuliano Spolavori.
>
> Toque no botão para entrar na comunidade. É totalmente gratuito.

![Convite comunidade WhatsApp](convite-comunidade-whatsapp-template-09-12.png)

Quando a pessoa tocar no botão, ela vai ser redirecionada direto para o link de convite da comunidade no WhatsApp.

**Pergunta**: qual nome oficial você quer usar para a comunidade? Precisamos disso para ajustar o nome certinho na mensagem e na arte antes de subir para aprovação.

Giu, o que acha? Aprovando (e já confirmando o nome da comunidade), a Amanda sobe amanhã de manhã como modelo de mensagem na Meta, para análise e aprovação. Assim que a Meta aprovar, o modelo já fica disponível para entrar na lista de disparo.

## 4. Contatos já cadastrados no portal (evitar reenvio)

Cruzando os alertas de cadastro recebidos por e-mail com a base de contatos do Nextags, os seguintes já se cadastraram no portal e podem ser excluídos de próximos disparos de convite:

| Organização / Responsável | Canal | Data do cadastro |
|---|---|---|
| RP Síndicos | Meta | 18/11 |
| Yuri Campos | Meta | 20/11 |
| Síndica | Outro (WhatsApp) | 02/12 |
| RL Síndico Profissionalk | Outro (WhatsApp) | 02/12 |
| Connnecta | Outro (WhatsApp) | 02/12 |
| Evidence Gestão de Condomínios | Outro (WhatsApp) | 03/12 |

**Observação**: RP Síndicos e Yuri Campos aparecem com canal "Meta", mas os dois também estavam na base de contatos do disparo Nextags. Ou seja, é possível que tenham sido impactados pelos dois canais, o anúncio da Meta e a mensagem de WhatsApp, antes de decidirem se cadastrar no portal. Isso mostra que cada pessoa pode ter uma jornada diferente até o cadastro: parte vai entrar com mais facilidade pelo disparo de WhatsApp, parte pelo anúncio da Meta, parte pelo Google, e em alguns casos pode ser a combinação de mais de um canal que gera a conversão.

Por estarem na lista de contatos do Nextags, os 6 (e não só os 4 do canal WhatsApp) devem ser excluídos do próximo disparo, independente de qual canal apareceu no alerta de cadastro.

## 6. Convite da reunião de quarta-feira — falta a Geórgia

Vi o convite que você enviou para a reunião de quarta, mas reparei que só está com o meu e-mail, o seu (Giu), a Mari e o Beto. Falta adicionar a Geórgia, que, pelo que eu entendi, o objetivo é a Mari e o Beto já conhecerem ela e terem agenda de treinamento e tudo mais, certo? Então precisa adicionar ela ali na agenda.

E você já chegou a combinar com ela, Giu, também sobre essa reunião essa semana?

Segue o e-mail dela para incluir:

`georgiamatsumagahvge@gmail.com`