# Retorno — Pontos pendentes e documentos enviados
**Agência Recria - Marketing, 07/12/2026**

---

## 1. Correção do acionador CliqueTesteGratis (Tag Manager)

Identificado o problema: a tag "Clique - Começar teste grátis" (GTM-TPTQTWJK) só disparava quando o link clicado continha `portal.elevags.com.br/entrar`. Os botões do site passaram a apontar só para `portal.elevags.com.br` (sem `/entrar`), então a tag parou de disparar desde 03/12.

Corrigido direto no Tag Manager (conta Eleva, login `eleva.gs@gmail.com`):

- Condição ajustada para: Click URL contém `portal.elevags.com.br`, e não contém `privacidade`, e não contém `termos` (pra não contar clique nos links de Política de Privacidade e Termos de Uso).
- Publicado como Versão 3, em 07/12/2026 às 18h03.
- Teste feito logo em seguida: clique no botão em aba anônima abriu `portal.elevags.com.br/entrar` normalmente.

## 2. Logo quadrado da Eleva no Google Ads

Sobre o pedido de subir um logo quadrado da Eleva, caso o nome da empresa seja aprovado no Google Ads: a conta já veio configurada de uma agência anterior, a Amanda não subiu o logo atual (que é a letra "á" de Área Comum). Se o seu Claude tiver acesso via extensão à conta do Google Ads, pode ser mais rápido ele mesmo fazer essa troca direto por lá, já que ele consegue acessar e ajustar.

## 3. Disparo Nextags — cliques e alerta de spam

A plataforma atualizou e agora o clique no link do disparo só aparece dentro do Gerenciador da Meta, não mais no painel da Nextags. Conferindo direto na Meta: dos envios, **215 cliques, taxa de 11,58%**.

Sobre o alerta de spam: não foi bloqueio nem suspensão da conta, só um aviso. Quando um número dispara para uma base grande de uma vez, uma parte das pessoas que não esperava a mensagem acaba bloqueando ou denunciando o número. Em volume, num período curto, isso faz a Meta identificar o padrão e emitir o alerta automaticamente.

**Encaminhamento**: dividir os próximos disparos em grupos menores (até 300-500 pessoas por vez), em vez de toda a base de uma vez, reduzindo o risco de um novo alerta.

Os custos cobrados foram conferidos e estão corretos para o volume de mensagens enviadas.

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

## 5. Falha de atribuição — Meta e Google

Encontrados cadastros reais no portal com canal de origem que não bate exatamente com o que as plataformas de anúncio contam como conversão. Documento detalhado já enviado separadamente (`cadastros-portal-atribuicao-04-12`) para repassar ao seu Claude investigar.
