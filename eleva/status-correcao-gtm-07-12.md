# Status — Correção do acionador CliqueTesteGratis
**RECRIA Marketing, 07/12/2026**

---

## O que foi feito

- Identificado o problema: o acionador da tag "Clique - Começar teste grátis" (tag Meta Pixel - Clique Teste Grátis), no contêiner `GTM-TPTQTWJK`, disparava só quando o Click URL continha `portal.elevags.com.br/entrar`. Os botões do site passaram a apontar só para `portal.elevags.com.br` (sem `/entrar`), então a tag parou de disparar desde 03/12.
- Corrigido direto no Tag Manager (conta Eleva, login `eleva.gs@gmail.com`), guiado passo a passo pela Amanda:
  - Condição alterada para: Click URL contém `portal.elevags.com.br`, E não contém `privacidade`, E não contém `termos` (para não contar cliques nos links de Política de Privacidade e Termos de Uso, que também apontam para o domínio do portal).
  - Publicado: **Versão 3 — "Correção CliqueTesteGratis"**, em 07/12/2026 18:03, por `eleva.gs@gmail.com`.

## Teste realizado

- 07/12/2026, 18:04 — clique no botão de teste grátis do site, em aba anônima. Abriu `portal.elevags.com.br/entrar` normalmente.
- Próximo passo: confirmar no Gerenciador de Eventos da Meta se o evento `CliqueTesteGratis` chegou a partir desse clique.
