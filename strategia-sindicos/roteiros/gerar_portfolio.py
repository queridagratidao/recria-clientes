# Gera o portfólio de roteiros da Strategia (HTML -> PDF via Playwright)
import base64, html, pathlib

BASE = pathlib.Path(__file__).parent
FONTS = pathlib.Path('/home/claude/fonts/node_modules/@fontsource/overpass/files')
LOGO = BASE.parent / 'marca' / 'strategia-logo-horizontal-texto-azul.png'

def e(s): return html.escape(s, quote=False)

# ---------------------------------------------------------------- conteúdo
CTA_PNP = ("E para saber mais sobre isso?", "É só seguir a Strategia Síndicos!")

SECOES = [
 {
  "id": "anuncios", "num": "01", "titulo": "Vídeos de anúncio (Meta Ads)",
  "intro": "Cinco roteiros para a campanha de geração de leads, gravados com os síndicos da Strategia como protagonistas. O texto fala em \"seu condomínio\" de propósito: o mesmo vídeo roda na campanha residencial e na comercial, sem precisar gravar duas vezes. Cada roteiro traz a estrutura por tempo, a direção de cena, a fala, a legenda e o CTA.",
  "itens": [
   {"cod": "AD-1", "titulo": "Gancho + autoridade + CTA",
    "meta": [("Duração", "~1min30"), ("Formato", "Vertical 9:16, talking head"), ("Uso", "Teste A/B · outubro")],
    "obj": "Estrutura clássica de anúncio: gancho que prende nos primeiros 3 segundos, desenvolvimento mostrando o problema e a solução, prova de autoridade (11 anos de mercado) e CTA de clique no botão.",
    "tabela": [
     ("0–5s", "Talking head, plano fechado, tom direto. É o gancho: precisa prender em 3s.", "\"Se o seu condomínio ainda resolve tudo no improviso, este vídeo é para você.\"<br><span class='obs'>Variações de gancho: trocar por uma dor específica (financeiro desorganizado, fornecedor caro, síndico sobrecarregado).</span>"),
     ("5–25s", "Mantém o talking head, desenvolvendo o problema com 2 ou 3 exemplos concretos.", "\"Reunião que, no fim das contas, não decide nada. Cobranças que ninguém sabe explicar o porquê. Manutenção preventiva que não existe, e só aparece quando já virou um problema grande. Esses são só alguns exemplos que ouvimos com frequência sobre a falta de uma gestão profissional, eficiente e clara.\""),
     ("25–55s", "Mantém o talking head ou corta para outro síndico complementando: solução e autoridade.", "\"A Strategia Síndicos realiza a gestão financeira, operacional e as responsabilidades legais do seu condomínio, para você ter mais tranquilidade e previsibilidade todos os meses. Não é à toa que já são 11 anos de experiência no mercado, em Porto Alegre e região.\""),
     ("55–90s", "Volta ao talking head. Texto na tela: \"Toque no botão\" + botão de CTA aparecendo.", "\"Toque no botão que vai aparecer na tela e vamos conversar sobre como funcionaria a gestão para o seu condomínio, residencial ou comercial. Ou, se preferir, fale conosco através do link da bio.\""),
    ],
    "legenda": "Se o seu condomínio ainda resolve tudo no improviso, chegou a hora de profissionalizar. São 11 anos cuidando da gestão financeira, operacional e legal de condomínios residenciais e comerciais. Toque no botão e vamos conversar, ou fale conosco pelo link da bio.",
    "cta": "Toque no botão para conversar, ou fale conosco pelo link da bio"},
   {"cod": "AD-2", "titulo": "Pergunta direta",
    "meta": [("Duração", "~1min"), ("Formato", "Vertical 9:16, talking head"), ("Uso", "Teste A/B · outubro")],
    "obj": "Formato de pergunta-convite, mais curto e direto, para quem já desconfia que a gestão atual não está boa mas ainda não parou para agir.",
    "tabela": [
     ("0–5s", "Talking head, plano fechado, tom de pergunta genuína.", "\"A gestão do seu condomínio hoje é transparente, clara e organizada?\""),
     ("5–15s", "Mantém o talking head, pausa curta depois da pergunta.", "\"Se a resposta foi não, ou você nem sabe responder direito, esse é o sinal.\""),
     ("15–40s", "Mantém o talking head ou corta para outro síndico.", "\"Se você não está satisfeito com a gestão atual do seu condomínio, convidamos você a nos conhecer. Somos a Strategia Síndicos, atuamos há 11 anos com gestão financeira, operacional e legal para condomínios residenciais e comerciais.\""),
     ("40–60s", "Volta ao talking head. Texto na tela: \"Saiba mais\" + botão de CTA.", "\"Toque no botão para saber mais sobre como podemos cuidar do seu condomínio.\""),
    ],
    "legenda": "A gestão do seu condomínio é transparente, clara e organizada? Se não está, conheça a Strategia Síndicos: gestão financeira, operacional e legal há 11 anos. Toque no botão para saber mais.",
    "cta": "Saiba mais"},
   {"cod": "AD-3", "titulo": "Chega de mais um ano insatisfeito",
    "meta": [("Duração", "~1min"), ("Formato", "Vertical 9:16, talking head"), ("Uso", "Teste A/B · novembro")],
    "obj": "Gancho evergreen: não fica datado quando a temporada de assembleias passa, e não afirma que a troca de síndico pode acontecer a qualquer momento (isso varia de condomínio para condomínio).",
    "tabela": [
     ("0–5s", "Talking head, plano fechado, tom de alerta amigável.", "\"Se os moradores do seu condomínio estão insatisfeitos com a gestão condominial atual, esse é o momento certo para conhecer a Strategia Síndicos Profissionais.\""),
     ("5–20s", "Mantém o talking head.", "\"Os moradores do seu condomínio não vão passar mais um ano insatisfeitos com a gestão atual, não é mesmo? Quanto antes a mudança acontecer, mais rápido vocês terão no seu condomínio clareza, organização e tranquilidade.\""),
     ("20–45s", "Mantém o talking head ou corta para outro síndico.", "\"A Strategia Síndicos faz a gestão de vários condomínios! São 11 anos de experiência em gestão residencial e comercial.\""),
     ("45–60s", "Volta ao talking head. Texto na tela: \"Fale conosco\" + botão de CTA.", "\"Toque no botão e vamos conversar sobre como podemos atender o seu condomínio.\""),
    ],
    "legenda": "Os moradores do seu condomínio não vão passar mais um ano insatisfeitos com a gestão atual. Conheça a Strategia Síndicos Profissionais: 11 anos de gestão financeira, operacional e legal. Toque no botão e vamos conversar.",
    "cta": "Toque no botão e vamos conversar"},
   {"cod": "AD-4", "titulo": "Dor latente, sem citar dado real",
    "meta": [("Duração", "~1min15"), ("Formato", "Vertical 9:16, talking head + corte de texto"), ("Uso", "Teste A/B · novembro")],
    "obj": "Abre com uma afirmação provocativa que, na edição, é revelada como \"é o que dizem\". Chama atenção sem precisar de dado real e sem identificar nenhum condomínio.",
    "tabela": [
     ("0–5s", "Talking head, plano fechado, tom provocador e direto.", "\"Muitos síndicos não querem, de fato, resolver os problemas do condomínio. Só empurram com a barriga.\""),
     ("5–10s", "Corte rápido. Texto na tela: \"É O QUE DIZEM\".", "\"É o que dizem muitos moradores que chegam até nós todos os dias.\""),
     ("10–35s", "Volta ao talking head.", "\"Eles procuram uma gestão mais eficiente, clara, transparente e organizada. Sabemos, sim, que sempre vão existir problemas em condomínio. A diferença é tapar os olhos ou resolver.\""),
     ("35–55s", "Mantém o talking head ou corta para outro síndico.", "\"Essa é a função do síndico: resolver as demandas estruturais, legais, financeiras, cuidar da revitalização predial e fazer com que tudo funcione da melhor forma possível no condomínio.\""),
     ("55–75s", "Volta ao talking head. Texto na tela: \"Toque no botão\" + botão de CTA.", "\"Quer saber como podemos gerir o seu condomínio? Toque no botão e vamos conversar.\""),
    ],
    "legenda": "Todo condomínio tem problema. A diferença está em resolver ou empurrar com a barriga. A Strategia Síndicos cuida da gestão financeira, operacional e legal há 11 anos. Toque no botão e vamos conversar.",
    "cta": "Toque no botão e vamos conversar"},
   {"cod": "AD-5", "titulo": "Como a Strategia atua no seu condomínio (residencial e comercial)",
    "meta": [("Duração", "~45s"), ("Formato", "Abertura e fechamento em câmera + narração sobre cenas"), ("Uso", "Duas versões: residencial e comercial")],
    "obj": "O formato mais fácil de produzir: só a abertura e o fechamento são gravados olhando para a câmera; o meio é montado na edição com cenas da equipe e a voz do síndico narrando por cima. Grava duas aberturas e reaproveita o mesmo fechamento nas duas versões.",
    "tabela": [
     ("0–4s<br>residencial", "Talking head, plano fechado, olhando para a câmera.", "\"Como a Strategia Síndicos atua em condomínios residenciais?\""),
     ("0–4s<br>comercial", "Mesma posição de câmera, só troca a frase. Grava logo em seguida, sem trocar de cenário.", "\"Como a Strategia Síndicos atua em condomínios comerciais?\""),
     ("4–35s", "Na edição: cenas soltas (equipe trabalhando, vistoria, financeiro) com a voz do síndico narrando por cima.", "\"A Strategia Síndicos atua há 11 anos em Porto Alegre e região, realizando a gestão financeira, operacional e legal dos condomínios! Tenha mais clareza, transparência e agilidade, e viva com mais tranquilidade.\""),
     ("35–45s", "Volta ao mesmo talking head do início.", "\"Se interessou? Então toque no botão para falar conosco, ou se preferir, acesse o link da bio.\""),
    ],
    "legenda": "Conheça como a Strategia Síndicos atua no seu condomínio, residencial ou comercial: gestão financeira, operacional e legal há 11 anos em Porto Alegre e região. Toque no botão para falar conosco, ou toque no link da bio.",
    "cta": "Toque no botão ou no link da bio"},
  ]},
 {
  "id": "educativos", "num": "02", "titulo": "Vídeos educativos (síndico falando para a câmera)",
  "intro": "Roteiros de autoridade técnica para o feed: o síndico explica um tema do dia a dia do condomínio em tom semiformal, simples e sem perder a autoridade. Podem ser lidos no teleprompter, decorados ou falados com as próprias palavras.",
  "itens": [
   {"cod": "Feed · 11/09", "titulo": "Caixinha de perguntas: sapatos e decoração no corredor",
    "meta": [("Formato", "Vertical curto, resposta direta para a câmera"), ("Objetivo", "Educar de forma leve e gerar engajamento")],
    "obj": "Reaproveita o formato de caixinha de perguntas dos Stories. Dor: dúvida comum e mal resolvida no dia a dia. Desejo: resposta clara e com respaldo técnico.",
    "falas": [
     "\"O morador pode usar o corredor para guardar sapatos ou decoração?",
     "A resposta é não, pessoal. Você não pode deixar objetos nas áreas comuns.",
     "Imagina um monte de sapatos, ou então alguns objetos grandes de decoração no corredor. Ali também é uma rota de fuga. Ou seja, em qualquer alarme de incêndio ou risco de incêndio, é por ali que todo mundo vai sair.",
     "Imagina sair tropeçando em calçado, ou chutando algum objeto de decoração. Isso pode ser um grande problema. E o próprio Corpo de Bombeiros pode dar um \"comunique-se\" para o condomínio.",
     "Então, não pode deixar objetos na área comum.",
     "Sou síndico(a) [nome] da Strategia Síndicos Profissionais, e se você quer saber mais sobre o dia a dia nos condomínios, nos siga aqui no Instagram.\"",
    ],
    "legenda": "Chegou na nossa caixinha: \"Posso guardar sapato ou enfeite no corredor do prédio?\" A resposta é mais séria do que parece e pode gerar multa. Assista o reels de hoje. Manda sua dúvida também: é só usar a caixinha do nosso story ou mandar no nosso direct.",
    "stories": ["Recebemos essa pergunta na caixinha essa semana. (print da pergunta)", "A resposta está no vídeo de hoje, e pode te poupar uma multa.", "Manda sua pergunta também: caixinha aberta nos stories."]},
   {"cod": "Feed · teleprompter", "titulo": "Lixo: a responsabilidade não termina na porta",
    "meta": [("Formato", "Teleprompter, com locais de gravação por trecho"), ("Objetivo", "Educar com autoridade técnica em tom direto")],
    "obj": "Dor: descarte incorreto sobrecarrega a equipe e gera problema para o condomínio todo. Desejo: entender até onde vai a responsabilidade de cada um. Cada trecho indica onde gravar, para o vídeo ganhar movimento.",
    "trechos": [
     ("O lixo sai do seu apartamento. Mas a responsabilidade não termina na porta.", "Dentro do espaço da Strategia, síndico(a) parado(a) olhando para a câmera."),
     ("Separar corretamente, embalar bem e respeitar o local e o horário de descarte parecem atitudes pequenas. Mas fazem uma diferença enorme na rotina do condomínio.", "Caminhando dentro do espaço da Strategia, falando e olhando para a câmera."),
     ("Porque quando alguém descarta errado, outra pessoa precisa recolher, limpar e resolver. E muitas vezes esse alguém é um colaborador ou morador que poderia estar cuidando de outras demandas.", "Segurando uma sacolinha, como se fosse descartar o lixo."),
     ("Ter uma boa convivência no condomínio também é pensar no outro.", "De volta à sala, ou na frente do prédio / área externa."),
     ("Sou o síndico(a) [nome] da Strategia Síndicos Profissionais, e se você quiser saber mais sobre o dia a dia nos condomínios, é só nos seguir!", "Ambiente interno ou externo, o que tiver a melhor iluminação no momento."),
    ],
    "legenda": "O lixo pode até sair da porta do seu apartamento. Mas a responsabilidade não termina ali. Pequenas atitudes (separar direito, embalar bem, respeitar o horário) facilitam o trabalho de quem cuida do condomínio. Comente SÍNDICO e olhe seu direct, ou fale conosco pelo link da bio.",
    "cta": "Comente SÍNDICO e olhe seu direct"},
   {"cod": "Feed · 16/10", "titulo": "Seguro do condomínio: a cobertura ainda faz sentido?",
    "meta": [("Formato", "Síndico(a) falando para a câmera"), ("Objetivo", "Educar com autoridade técnica"), ("Plano B", "Post estático, se não der para gravar")],
    "obj": "Dor: apólice desatualizada ou insuficiente, descoberta só na hora do sinistro. Desejo: cobertura adequada e revisada com regularidade.",
    "falas": [
     "\"Seu condomínio tem seguro obrigatório contra incêndio, mas você sabe se o valor da cobertura ainda faz sentido hoje?",
     "Muitos condomínios contratam a apólice uma vez e nunca mais revisam, mesmo com o valor do imóvel e das obras mudando com o tempo.",
     "Na hora do sinistro, é aí que se descobre que a cobertura não é suficiente. E quem paga a diferença é o próprio condomínio, no rateio.",
     "Vale a pena revisar a apólice pelo menos uma vez por ano.",
     "Sou síndico(a) [nome] da Strategia Síndicos Profissionais, e se você quer saber mais sobre o dia a dia nos condomínios, nos siga aqui no Instagram.\"",
    ],
    "legenda": "Seguro desatualizado só vira problema na hora que mais dói: durante o sinistro. Comente SEGURO e olhe o seu direct, nossa equipe vai te orientar.",
    "cta": "Comente SEGURO",
    "stories": ["Você sabe quando foi a última revisão do seguro do seu condomínio? (enquete: Sei / Não faço ideia)", "Comenta SEGURO no vídeo de hoje."]},
   {"cod": "Feed · gancho curto", "titulo": "6 riscos de perseguir quem questiona as contas",
    "meta": [("Formato", "Gancho curto em vídeo + explicação na legenda"), ("Objetivo", "Transparência na gestão e autoridade")],
    "obj": "Começou como teleprompter longo e foi trocado por um gancho curto: grava rápido, sem decorar texto, e a explicação completa dos 6 riscos vai na legenda. Gravado com cada um dos 5 síndicos, para gerar material para os meses seguintes.",
    "tabela": [
     ("0–4s", "Câmera atrás do notebook, síndico digitando, sem olhar para a câmera.", "Texto na tela: \"6 riscos GRAVES quando o síndico persegue quem questiona as contas.\""),
     ("4–8s", "Corta para o síndico olhando para a câmera, tom sério.", "\"Questionar despesas, contratos e decisões é um direito do morador! O síndico que não respeita isso está realizando uma gestão ineficiente... Continua na legenda.\""),
    ],
    "legenda_lista": ["Quando o síndico persegue quem questiona as contas, o problema não é só financeiro, é estrutural.",
      "Risco 1: violação do direito de fiscalização. O condômino pode e deve acompanhar a gestão.",
      "Risco 2: abuso de poder. Síndico não é autoridade absoluta e pode ser destituído.",
      "Risco 3: responsabilização por danos. Exposição ou intimidação podem gerar indenização.",
      "Risco 4: anulação de decisões. Assembleias com pressão ou impedimento podem ser invalidadas.",
      "Risco 5: auditoria e investigação. Sem transparência, o caso pode ir parar no Judiciário.",
      "Risco 6: desvalorização do condomínio. Conflito afasta moradores e impacta o valor dos imóveis.",
      "Salve este conteúdo e consulte sempre que precisar! Se deseja conhecer mais sobre a gestão da Strategia, comente SÍNDICO e entraremos em contato pelo seu direct, ou clique no link da bio."],
    "cta": "Comente SÍNDICO e olhe seu direct"},
  ]},
 {
  "id": "pnp", "num": "03", "titulo": "Série \"Pode ou não pode?\"",
  "intro": "Série em formato de entrevista: uma pessoa pergunta fora de câmera e o síndico responde olhando direto para a lente. As dúvidas foram divididas em quatro episódios, distribuídos ao longo dos meses para manter a série viva, e todos fecham com a mesma pergunta de CTA.",
  "itens": [
   {"cod": "Parte 1", "titulo": "Cortar água, churrasco, desconto, furadeira",
    "meta": [("Publicação", "1ª quinzena de dezembro"), ("Formato", "Entrevista em dupla")],
    "qa": [("O condomínio pode cortar a água de quem está inadimplente?", "Não pode. Essa atitude traz risco jurídico real para o síndico e para o condomínio."),
           ("Pode fazer churrasco na sacada do apartamento?", "Se for uma sacada gourmet, preparada para isso, pode."),
           ("Dá para dar desconto para quem paga a dívida do condomínio em atraso?", "Se quem paga em dia não recebe desconto, quem está atrasado também não deveria receber. Então, não pode."),
           ("Usar furadeira no domingo é permitido?", "Não pode. A convenção do condomínio proíbe esse tipo de barulho no domingo."), CTA_PNP],
    "legenda": "Pode ou não pode? Separamos as dúvidas mais frequentes sobre o dia a dia do condomínio. Você também tem alguma dúvida do que pode e não pode no seu condomínio? Deixe nos comentários e responderemos.",
    "cta": "Comente sua dúvida"},
   {"cod": "Parte 2", "titulo": "Carregador elétrico, cobertura de garagem, namorada moradora, visitante",
    "meta": [("Publicação", "2ª quinzena de fevereiro"), ("Formato", "Entrevista em dupla")],
    "qa": [("Pode instalar um carregador de carro elétrico na vaga da garagem?", "Pode, sim. No Rio Grande do Sul é permitido, desde que respeitadas as normas técnicas de segurança e a capacidade da rede elétrica do prédio. Em outros estados, vale conferir a legislação local."),
           ("É permitido colocar uma cobertura na vaga de garagem?", "Pode, desde que a instalação seja aprovada em assembleia."),
           ("E se o morador quiser instalar a cobertura por conta própria, sem aprovação?", "Não pode. E ainda corre o risco de ter prejuízo, precisando desfazer a instalação depois."),
           ("Dá para cadastrar a namorada como moradora do apartamento?", "Não pode, a não ser que exista união estável reconhecida."),
           ("Liberar a entrada de visitante sem fazer o cadastro na portaria, pode?", "Não pode. Isso compromete a segurança de todo o condomínio."), CTA_PNP],
    "legenda": "Pode ou não pode? Separamos as dúvidas mais frequentes sobre o dia a dia do condomínio. Deixe sua dúvida nos comentários.",
    "cta": "Comente sua dúvida",
    "nota": "Movida para fevereiro de propósito: é quando o assunto assembleia volta a esquentar, e o episódio reforça autoridade nesse momento."},
   {"cod": "Parte 3", "titulo": "Visita de madrugada, comércio em casa, carro grande, fumar",
    "meta": [("Publicação", "Final de outubro"), ("Formato", "Entrevista em dupla")],
    "qa": [("É permitido receber visita de madrugada no condomínio?", "Sim, pode. Não existe nenhuma restrição de horário para receber visitas."),
           ("Dá para usar o apartamento como ponto comercial, atendendo clientes?", "Se houver atendimento ao público no local, não pode. Isso muda a natureza do uso residencial do imóvel."),
           ("E se o carro do morador for maior que a vaga de garagem, pode estacionar mesmo assim?", "Ter o carro, pode. Mas estacionar dentro do condomínio ocupando mais espaço do que a vaga permite, não pode."),
           ("Morador pode fumar dentro do próprio apartamento?", "Se a fumaça está incomodando ou prejudicando a saúde do vizinho, não pode, mesmo sendo dentro da própria unidade."), CTA_PNP],
    "legenda": "Pode ou não pode? Separamos as dúvidas mais frequentes sobre o dia a dia do condomínio. Deixe sua dúvida nos comentários.",
    "cta": "Comente sua dúvida"},
   {"cod": "Parte 4", "titulo": "Culto no salão, sapato na porta, câmera, culto no apartamento",
    "meta": [("Publicação", "Meio de novembro"), ("Formato", "Entrevista em dupla")],
    "qa": [("Pode realizar culto religioso no salão de festas do condomínio?", "No salão de festas, não pode. Esse espaço tem finalidade diferente e precisa seguir o regulamento de uso."),
           ("É permitido deixar os sapatos do lado de fora da porta do apartamento?", "Não pode. A área comum, incluindo o corredor, não pode ser usada para guardar objetos pessoais."),
           ("Dá para instalar uma câmera apontada para a porta do vizinho?", "Não pode. Instalar câmera voltada para a porta de outro morador fere a LGPD."),
           ("E fazer um culto religioso dentro do próprio apartamento, pode?", "Pode, desde que respeite as regras do condomínio e não incomode os vizinhos."), CTA_PNP],
    "legenda": "Pode ou não pode? Separamos as dúvidas mais frequentes sobre o dia a dia do condomínio. Deixe sua dúvida nos comentários.",
    "cta": "Comente sua dúvida"},
  ]},
 {
  "id": "humor", "num": "04", "titulo": "Humor e identificação (vídeos sem fala)",
  "intro": "Vídeos curtos em que ninguém fala para a câmera: só a cena, a expressão e o gesto. O texto entra na edição. São rápidos de gravar e aproximam a marca do público, equilibrando o tom mais técnico dos outros formatos.",
  "itens": [
   {"cod": "Feed · ~10s", "titulo": "\"Fico à disposição\"",
    "meta": [("Formato", "Vertical, sem fala, texto na edição"), ("Referência", "instagram.com/p/CeGe8Enl5AC")],
    "obj": "Humor de rotina de gestão: a mensagem para o morador que sempre termina com \"fico à disposição\". Câmera pegando a parte de trás do notebook e o síndico de frente, digitando.",
    "tabela": [
     ("Cena 1", "Pessoa digitando no notebook, tela visível, ar tranquilo e neutro.", "Texto na edição: \"Finalizando o e-mail com 'fico à disposição'\""),
     ("Cena 2", "Pessoa olha de leve para a câmera ou para cima, expressão cansada ou de alívio, leve sorriso.", "Texto na edição: \"Torcendo para que ninguém precise da minha disposição\""),
    ],
    "legenda": "Tem dias que a mensagem do síndico termina assim. Sempre. Você também \"fica à disposição\" torcendo para ninguém precisar dela? Comenta aqui.",
    "cta": "Comente aqui"},
   {"cod": "Feed · 15–20s", "titulo": "\"Motivação\": o porta-retrato BOLETOS",
    "meta": [("Formato", "Vertical, sem fala, 3 momentos"), ("Referência", "instagram.com/p/DUGVTVbEXPY")],
    "obj": "Brinca com o clichê da \"motivação\" no trabalho, com uma virada irônica ligada à rotina do síndico.",
    "tabela": [
     ("Momento 1", "Síndico(a) à mesa, notebook aberto, ar cansado, digitando. Na mesa, um porta-retrato virado de costas para a câmera.", "Texto na tela: \"Quando estou cansado(a) no trabalho, mas lembro da minha motivação.\""),
     ("Momento 2", "Síndico(a) pega o porta-retrato com as duas mãos e olha para ele, ainda de costas para a câmera.", "(o mesmo texto continua na tela)"),
     ("Momento 3", "Reveal: a câmera mostra o porta-retrato de frente, com a palavra \"BOLETOS\" escrita à mão no lugar da foto.", "Sem texto adicional. O reveal fala por si."),
    ],
    "legenda": "A motivação de quem cuida de condomínio é bem mais simples do que parece. Por aí, é assim também?",
    "cta": "Sem CTA de conversão: post de identificação"},
  ]},
 {
  "id": "campo", "num": "05", "titulo": "Síndico em campo e conversão",
  "intro": "Reels com o síndico caminhando pelo condomínio ou falando de perto com o público. Um usa o humor para mostrar um problema real; o outro fecha o mês convidando quem já está insatisfeito a dar o primeiro passo.",
  "itens": [
   {"cod": "Feed · 20/11", "titulo": "O grupo de WhatsApp que substituiu a assembleia",
    "meta": [("Formato", "Reels, síndico em campo, tom leve"), ("Objetivo", "Geração de demanda")],
    "obj": "Dor: decisões importantes tomadas informalmente no grupo. Desejo: decisão formal, documentada e válida.",
    "tabela": [
     ("Gancho<br>0–3s", "Síndico com o celular na mão.", "\"Reforma aprovada... numa figurinha de like. Sério?\""),
     ("Corpo", "Síndico caminha pelo condomínio narrando, com humor, os \"grandes momentos\" decididos no grupo.", "Reforma aprovada por \"like\", taxa extra combinada às 2h da manhã."),
     ("Fechamento", "Síndico para, tom mais sério.", "\"Grupo é ótimo para aviso. Decisão de condomínio precisa de assembleia, convocação e ata. Sempre.\""),
    ],
    "legenda": "\"Decidimos no grupo\" não é decisão de condomínio. É só decisão de quem estava online naquela hora. No vídeo de hoje, mostramos por que isso não tem validade nenhuma, e o que fazer no lugar.",
    "stories": ["Alguma decisão importante do seu condomínio já foi tomada só pelo grupo de WhatsApp? (enquete: Já, mais de uma vez / Nunca / Não sei dizer)"]},
   {"cod": "Feed · 27/11", "titulo": "Se você já sabe que a gestão não está funcionando",
    "meta": [("Formato", "Reels, síndico parado falando para a câmera"), ("Objetivo", "Conversão direta")],
    "obj": "Para o morador que sabe que precisa mudar, mas não sabe como começar. Tom próximo e acolhedor, fechando o mês.",
    "tabela": [
     ("Gancho<br>0–3s", "Síndico, plano fechado.", "\"Se você já sabe que a gestão do seu condomínio não está funcionando, esse vídeo é para você.\""),
     ("Corpo", "Tom direto e pessoal.", "Os sinais comuns: contrato vencido, contas pouco claras, manutenção atrasada, decisões tomadas no grupo de WhatsApp."),
     ("Fechamento", "Convite ao diagnóstico gratuito.", "CTA em texto na tela."),
    ],
    "legenda": "Você já notou: contrato vencido, contas pouco claras, manutenção sempre atrasada, grupo de WhatsApp decidindo o que devia ser assembleia. Cada item, sozinho, parece pequeno. Juntos, eles formam o motivo de tanta gente continuar insatisfeita. O primeiro passo é simples: um diagnóstico gratuito mostra exatamente onde está o problema e o que muda com gestão profissional. Comente MUDAR e a nossa equipe te chama no direct.",
    "cta": "Comente MUDAR",
    "stories": ["O que mais te incomoda na gestão atual do seu condomínio? (caixa de pergunta)", "No vídeo de hoje, direto do síndico: cada problema pequeno, sozinho, parece tolerável. Juntos, eles cansam.", "Comenta MUDAR no vídeo de hoje. A gente começa a conversa com você."]},
  ]},
 {
  "id": "edicao", "num": "06", "titulo": "Formatos montados na edição",
  "intro": "Formatos pensados para render muito com pouco tempo de gravação: o síndico grava só a abertura e o fechamento, e o miolo é montado na edição com o material que a Strategia vai enviando. Servem tanto para o feed quanto para anúncio.",
  "itens": [
   {"cod": "Feed + anúncio", "titulo": "Antes e depois da gestão Strategia",
    "meta": [("Formato", "Abertura e fechamento em câmera, miolo na edição"), ("Uso", "Feed orgânico e criativo de anúncio")],
    "obj": "Mostra a transformação que a gestão traz, com fotos e vídeos reais de antes e depois. Não precisa gravar duas versões.",
    "tabela": [
     ("0–5s", "Talking head, plano fechado.", "\"Gestão Strategia: olha esse antes e depois!\""),
     ("5–20s", "Na edição: fotos e vídeos de antes e depois enviados pela Strategia (planilha desorganizada e organizada, área comum, revitalização predial).", "Sem fala. Pode entrar música ou narração."),
     ("Fechamento", "Volta ao talking head.", "\"Se interessou? Se quiser que a Strategia cuide do seu condomínio, toque em saiba mais ou no link da bio e fale conosco.\""),
    ],
    "legenda": "Um antes e depois real dos condomínios que a Strategia gerencia: reunião sem pauta virou assembleia organizada, boleto sem controle virou previsão mês a mês. Quer isso para o seu condomínio? Toque em saiba mais ou no link da bio.",
    "cta": "Saiba mais / link da bio"},
   {"cod": "Série", "titulo": "Coisas que só acontecem em condomínio",
    "meta": [("Formato", "Vinheta de abertura e fechamento reaproveitável"), ("Uso", "Vários episódios")],
    "obj": "A abertura e o fechamento são gravados uma vez e reaproveitados em todos os episódios. O miolo (as situações de humor e identificação) é montado com o material que a Strategia repassa, sem depender de agendar acesso a um condomínio.",
    "tabela": [
     ("0–5s", "Talking head, plano fechado, tom leve de convite.", "\"Olá, sou o síndico(a) [nome] da Strategia, e essa é a série: coisas que só acontecem em condomínio!\""),
     ("5s em diante", "Na edição: as situações do episódio, com vídeos e fotos enviados pela Strategia.", "Sem fala. A situação fala por si."),
     ("Fechamento", "Volta ao talking head.", "\"Se interessou? Então, siga a Strategia para mais conteúdos como esse!\""),
    ],
    "legenda": "Coisas que só acontecem em condomínio, episódio de hoje. Comenta aqui se você já passou por isso, e segue a Strategia para ver os próximos.",
    "cta": "Comente aqui embaixo",
    "nota": "O \"fale conosco no link da bio\" entra como texto na edição, sem precisar ser falado."},
  ]},
]

VLOG_CLIPES = [
 ("1", "Abertura", "Selfie, sorrindo, no começo do dia (no carro estacionado, na entrada do escritório ou do condomínio).", "\"Vem comigo num dia de síndica da Strategia!\""),
 ("2", "8h · Vistoria", "Vistoria nas áreas comuns: garagem, casa de máquinas, reservatórios, hall. Pode ser só a câmera mostrando o lugar.", ""),
 ("3", "Equipe", "Conversa rápida com o zelador ou um funcionário sobre as demandas da semana (de longe, sem áudio).", ""),
 ("4", "Obra", "Acompanhando uma pintura, obra ou reforma.", "\"Vim ver se a pintura da fachada está ficando como combinado.\""),
 ("5", "Orçamentos", "Comparando orçamentos (tela ou papéis, sem valores legíveis). Ou: celular apoiado de longe, síndica à mesa falando ao telefone com um fornecedor.", ""),
 ("6", "12h · Almoço", "Clipe rápido da pausa: o prato, a mesa ou a síndica de longe.", ""),
 ("7", "Deslocamento", "Selfie no carro (parado!) ou chegando em outro prédio.", "\"Agora estamos indo visitar outro condomínio.\""),
 ("8", "Contas", "Conferindo contas e o fundo de reserva para a prestação de contas (sem números legíveis).", ""),
 ("9", "16h · Assembleia", "Organizando a pauta e os documentos de uma assembleia.", ""),
 ("10", "WhatsApp", "Celular apoiado de longe, síndica respondendo o grupo do condomínio, com a voz ao fundo. Sem mostrar a conversa.", "\"Boa tarde, pessoal! Já acionamos a empresa e amanhã cedo eles passam para resolver.\""),
 ("11", "Fechamento", "Selfie no fim do dia, em lugar calmo e bem iluminado.", "\"E esse foi um exemplo de um dos nossos dias cuidando da nossa carteira de condomínios. Cada dia é único: tem dias mais corridos e dias mais leves, porque a rotina do síndico é bem diferente de uma rotina convencional. Ficou com alguma dúvida sobre a rotina do síndico? Deixa aqui nos comentários, que a gente vai produzir mais conteúdo para deixar tudo mais claro para vocês.\""),
]

# ---------------------------------------------------------------- render
def meta_html(meta):
    return "<div class='meta'>" + "".join(f"<span><b>{e(k)}</b> {e(v)}</span>" for k, v in meta) + "</div>"

def item_html(it):
    h = [f"<article class='rot'><div class='rhead'><span class='cod'>{e(it['cod'])}</span><h3>{e(it['titulo'])}</h3></div>"]
    h.append(meta_html(it['meta']))
    if it.get('obj'):
        h.append(f"<p class='obj'>{e(it['obj'])}</p>")
    if it.get('tabela'):
        h.append("<table class='cenas'><thead><tr><th>Tempo</th><th>Visual / direção</th><th>Fala / texto na tela</th></tr></thead><tbody>")
        for t, v, f in it['tabela']:
            h.append(f"<tr><td class='t'>{t}</td><td class='v'>{e(v)}</td><td class='f'>{f if '<' in f else e(f)}</td></tr>")
        h.append("</tbody></table>")
    if it.get('falas'):
        h.append("<div class='label'>Roteiro para gravação</div><div class='fala'>" + "".join(f"<p>{e(p)}</p>" for p in it['falas']) + "</div>")
    if it.get('trechos'):
        h.append("<div class='label'>Roteiro (teleprompter)</div><ol class='trechos'>")
        for f, onde in it['trechos']:
            h.append(f"<li><p>{e(f)}</p><span class='onde'>Onde gravar: {e(onde)}</span></li>")
        h.append("</ol>")
    if it.get('qa'):
        h.append("<div class='label'>Roteiro (pergunta fora de câmera · resposta olhando para a lente)</div><div class='qa'>")
        for q, r in it['qa']:
            h.append(f"<div class='q'><span>P</span>{e(q)}</div><div class='r'><span>R</span>{e(r)}</div>")
        h.append("</div>")
    if it.get('legenda') or it.get('legenda_lista'):
        body = e(it['legenda']) if it.get('legenda') else "".join(f"<p>{e(p)}</p>" for p in it['legenda_lista'])
        h.append(f"<div class='leg'><div class='label'>Legenda</div><div>{body}</div></div>")
    extras = []
    if it.get('cta'): extras.append(f"<div><b>CTA</b> {e(it['cta'])}</div>")
    if it.get('stories'): extras.append("<div><b>Stories</b> " + " · ".join(f"S{i+1}: {e(s)}" for i, s in enumerate(it['stories'])) + "</div>")
    if it.get('nota'): extras.append(f"<div><b>Nota</b> {e(it['nota'])}</div>")
    if extras: h.append("<div class='extras'>" + "".join(extras) + "</div>")
    h.append("</article>")
    return "".join(h)

def font_face():
    out = []
    for w in (400, 600, 700, 800, 900):
        for st in ("normal", "italic") if w == 400 else ("normal",):
            b = base64.b64encode((FONTS / f'overpass-latin-{w}-{st}.woff2').read_bytes()).decode()
            out.append(f"@font-face{{font-family:'Overpass';font-weight:{w};font-style:{st};src:url(data:font/woff2;base64,{b}) format('woff2')}}")
    return "\n".join(out)

logo = base64.b64encode(LOGO.read_bytes()).decode()
total = sum(len(s['itens']) for s in SECOES) + 1

toc = "".join(f"<li><span class='n'>{s['num']}</span>{e(s['titulo'])}<span class='c'>{len(s['itens'])} roteiro{'s' if len(s['itens'])>1 else ''}</span></li>" for s in SECOES)
toc += "<li><span class='n'>07</span>Vlog de bastidores: \"Um dia de síndica na Strategia\"<span class='c'>1 roteiro</span></li>"

secoes_html = ""
for s in SECOES:
    secoes_html += f"<section class='sec'><div class='sechead'><span class='secnum'>{s['num']}</span><h2>{e(s['titulo'])}</h2></div><p class='intro'>{e(s['intro'])}</p>"
    secoes_html += "".join(item_html(it) for it in s['itens']) + "</section>"

vlog = "<section class='sec'><div class='sechead'><span class='secnum'>07</span><h2>Vlog de bastidores</h2></div>"
vlog += "<p class='intro'>Roteiro de gravação entregue à síndica, para ela mesma captar a própria rotina ao longo de um dia normal de trabalho. A ideia é mostrar, de forma leve e natural, o trabalho que acontece nos bastidores. Não é um vídeo de venda.</p>"
vlog += "<article class='rot'><div class='rhead'><span class='cod'>Feed · 11/12</span><h3>Um dia de síndica na Strategia</h3></div>"
vlog += meta_html([("Quem grava", "A própria síndica, no celular"), ("Duração final", "60 a 90 segundos"), ("Formato", "Vertical, clipes de 5 a 10s")])
vlog += "<p class='obj'>Ao longo do dia, a síndica grava clipes curtos em cada momento da rotina, misturando falas em selfie com imagens do ambiente. Na edição entram música, os horários na tela e a capa. As falas são sugestões: ela fala do jeito dela. O roteiro também traz referências de vlogs de outras áreas, uma alternativa de narração por áudio para quem prefere não aparecer falando e cuidados de privacidade (rostos só com permissão; sem placas, documentos ou valores; nunca gravar dirigindo).</p>"
vlog += "<table class='cenas vlog'><thead><tr><th>#</th><th>Momento</th><th>O que gravar</th><th>Fala sugerida</th></tr></thead><tbody>"
for n, m, o, f in VLOG_CLIPES:
    vlog += f"<tr><td class='t'>{n}</td><td class='v'><b>{e(m)}</b></td><td class='v'>{e(o)}</td><td class='f'>{e(f) if f else '<span class=obs>(sem fala)</span>'}</td></tr>"
vlog += "</tbody></table>"
vlog += "<div class='extras'><div><b>Plano B</b> Se não der para gravar, entra um post estático com a foto da síndica e a rotina explicada na legenda.</div><div><b>Alternativa</b> Gravar só as imagens e mandar áudios narrando cada clipe, começando com o número do vídeo (\"Áudio do vídeo 1, abertura: ...\").</div></div>"
vlog += "</article></section>"

HTML = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Portfólio de Roteiros · Strategia Síndicos</title>
<style>
{font_face()}
@page{{size:A4;margin:14mm 15mm 15mm}}
@page:first{{margin:0}}
:root{{--navy:#001F4B;--navy2:#011633;--blue:#155DFD;--mid:#05399C;--orange:#EA2F06;--ink:#1E1D1F;--grey:#575757;--line:#DCE3EF;--soft:#F3F6FB;--bege:#FFFDFA}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:'Overpass',sans-serif;color:var(--ink);font-size:9.6pt;line-height:1.5;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.capa{{height:297mm;width:210mm;background:var(--navy2);color:#fff;position:relative;overflow:hidden;page-break-after:always;padding:22mm 20mm}}
.capa .chess{{position:absolute;right:-30mm;top:-30mm;width:150mm;height:150mm;transform:rotate(45deg);opacity:.08;
 background-image:conic-gradient(#fff 25%,transparent 0 50%,#fff 0 75%,transparent 0);background-size:20mm 20mm}}
.capa .logo{{background:#fff;display:inline-block;padding:5mm 6mm;border-radius:3mm}}
.capa .logo img{{height:15mm;display:block}}
.capa .kicker{{margin-top:62mm;font-weight:700;letter-spacing:.18em;text-transform:uppercase;font-size:9pt;color:#9DB6E8}}
.capa h1{{font-size:44pt;line-height:1.02;font-weight:900;margin:5mm 0 0;letter-spacing:-.01em}}
.capa h1 .hl{{background:var(--orange);padding:0 3mm;white-space:nowrap}}
.capa .sub{{font-size:13pt;margin-top:8mm;max-width:150mm;color:#D7E1F5;line-height:1.45}}
.capa .stats{{display:flex;gap:10mm;margin-top:14mm}}
.capa .stats div{{border-left:2px solid var(--orange);padding-left:4mm}}
.capa .stats b{{display:block;font-size:24pt;font-weight:900;line-height:1}}
.capa .stats span{{font-size:8.5pt;color:#B9C8E6;text-transform:uppercase;letter-spacing:.08em}}
.capa .rodape{{position:absolute;left:20mm;right:20mm;bottom:18mm;border-top:1px solid rgba(255,255,255,.2);padding-top:5mm;display:flex;justify-content:space-between;font-size:9pt;color:#B9C8E6}}
.capa .rodape b{{color:#fff}}
.sobre{{page-break-after:always}}
.sobre h2{{font-size:20pt;font-weight:900;color:var(--navy);margin:0 0 4mm}}
.sobre p{{font-size:10.5pt;max-width:165mm;margin:0 0 3mm}}
.toc{{list-style:none;padding:0;margin:8mm 0 0;border-top:1px solid var(--line)}}
.toc li{{display:flex;align-items:baseline;padding:3.2mm 0;border-bottom:1px solid var(--line);font-size:11pt;font-weight:600;color:var(--navy)}}
.toc .n{{color:var(--orange);font-weight:900;width:12mm}}
.toc .c{{margin-left:auto;font-size:8.5pt;color:var(--grey);font-weight:400;text-transform:uppercase;letter-spacing:.06em}}
.principios{{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin-top:9mm}}
.principios div{{background:var(--soft);border-radius:2mm;padding:4mm 5mm;font-size:9pt}}
.principios b{{display:block;color:var(--navy);font-size:10pt;margin-bottom:1mm}}
.sec{{page-break-before:always}}
.sechead{{display:flex;align-items:center;gap:4mm;border-bottom:3px solid var(--navy);padding-bottom:3mm;margin-bottom:4mm}}
.secnum{{background:var(--navy);color:#fff;font-weight:900;font-size:13pt;width:11mm;height:11mm;display:flex;align-items:center;justify-content:center;border-radius:1.5mm}}
.sechead h2{{margin:0;font-size:17pt;font-weight:900;color:var(--navy);line-height:1.15}}
.intro{{color:var(--grey);font-size:10pt;margin:0 0 6mm}}
.rot{{border:1px solid var(--line);border-radius:2.5mm;padding:5mm 5.5mm;margin-bottom:6mm}}
.rhead,.meta,.obj,.label,.cenas thead{{break-after:avoid}}
.qa .q{{break-after:avoid}}
.leg,.extras,.fala p,.trechos li{{break-inside:avoid}}
.leg{{break-after:avoid}}.cenas tr:last-child{{break-after:avoid}}
.vlog .v{{width:auto}}.vlog td:nth-child(2){{width:24mm}}.vlog td:nth-child(3){{width:38%}}
.rhead{{display:flex;align-items:baseline;gap:3mm;flex-wrap:wrap}}
.cod{{background:var(--orange);color:#fff;font-weight:800;font-size:8pt;padding:.6mm 2.2mm .3mm;border-radius:1mm;text-transform:uppercase;letter-spacing:.05em;white-space:nowrap}}
.rhead h3{{margin:0;font-size:13pt;font-weight:800;color:var(--navy);line-height:1.25}}
.meta{{display:flex;flex-wrap:wrap;gap:1.5mm 5mm;margin:2.5mm 0 2.5mm;font-size:8.3pt;color:var(--grey)}}
.meta b{{color:var(--mid);font-weight:700;text-transform:uppercase;font-size:7.4pt;letter-spacing:.06em;margin-right:1mm}}
.obj{{margin:0 0 3.5mm;font-size:9.2pt}}
.label{{font-size:7.4pt;font-weight:800;text-transform:uppercase;letter-spacing:.09em;color:var(--mid);margin:3mm 0 1.5mm}}
table.cenas{{width:100%;border-collapse:collapse;font-size:8.8pt}}
.cenas th{{background:var(--navy);color:#fff;text-align:left;font-size:7.4pt;text-transform:uppercase;letter-spacing:.07em;padding:1.8mm 2.5mm 1.3mm;font-weight:700}}
.cenas td{{padding:2.2mm 2.5mm;border-bottom:1px solid var(--line);vertical-align:top}}
.cenas tr:nth-child(even) td{{background:var(--soft)}}
.cenas tr{{break-inside:avoid}}
.cenas .t{{font-weight:800;color:var(--orange);white-space:nowrap;width:17mm}}
.cenas .v{{color:var(--grey);width:36%}}
.cenas .f{{color:var(--ink)}}
.obs{{color:var(--grey);font-size:8pt;font-style:italic}}
.fala{{background:var(--soft);border-left:3px solid var(--blue);padding:3mm 4.5mm;border-radius:0 2mm 2mm 0}}
.fala p{{margin:0 0 1.6mm}}.fala p:last-child{{margin:0}}
.trechos{{margin:0;padding:0;list-style:none;counter-reset:t}}
.trechos li{{counter-increment:t;position:relative;padding:2.2mm 0 2.2mm 9mm;border-bottom:1px solid var(--line)}}
.trechos li:before{{content:counter(t);position:absolute;left:0;top:2.2mm;width:6mm;height:6mm;background:var(--navy);color:#fff;font-weight:800;font-size:8pt;display:flex;align-items:center;justify-content:center;border-radius:1mm}}
.trechos p{{margin:0}}
.onde{{font-size:8pt;color:var(--grey);font-style:italic}}
.qa .q,.qa .r{{display:flex;gap:2.5mm;padding:1.6mm 0}}
.qa .q{{color:var(--grey);border-top:1px solid var(--line);padding-top:2.4mm}}
.qa .q:first-child{{border-top:0}}
.qa .r{{font-weight:600;color:var(--navy)}}
.qa span{{flex:none;width:5mm;height:5mm;border-radius:1mm;font-size:7.5pt;font-weight:900;display:flex;align-items:center;justify-content:center;margin-top:.3mm}}
.qa .q span{{background:var(--line);color:var(--mid)}}
.qa .r span{{background:var(--orange);color:#fff}}
.leg{{margin-top:3mm;font-size:8.8pt;color:var(--ink)}}
.leg p{{margin:0 0 1mm}}
.extras{{margin-top:3mm;padding-top:2.5mm;border-top:1px dashed var(--line);font-size:8.5pt;color:var(--grey);display:grid;gap:1.2mm}}
.extras b{{color:var(--navy);text-transform:uppercase;font-size:7.4pt;letter-spacing:.07em;margin-right:1.5mm}}
</style></head><body>
<div class="capa"><div class="chess"></div>
 <div class="logo"><img src="data:image/png;base64,{logo}"></div>
 <div class="kicker">Portfólio de roteiros · Set–Dez 2026</div>
 <h1>Roteiros de vídeo<br>para a <span class="hl">Strategia</span></h1>
 <div class="sub">Anúncios, vídeos educativos, séries, humor e bastidores criados para o Instagram e o Meta Ads da Strategia Síndicos Profissionais, de Porto Alegre.</div>
 <div class="stats"><div><b>{total}</b><span>roteiros</span></div><div><b>7</b><span>formatos</span></div><div><b>5</b><span>anúncios</span></div></div>
 <div class="rodape"><span>Estratégia de conteúdo e roteiro: <b>Amanda · Recria Marketing</b></span><span>Strategia Síndicos Profissionais</span></div>
</div>
<div class="sobre">
 <h2>Sobre este material</h2>
 <p>A Strategia é uma empresa de síndicos profissionais que faz a gestão financeira, operacional e legal de condomínios residenciais e comerciais em Porto Alegre e região. Os roteiros abaixo foram escritos para a própria equipe de síndicos gravar, sem atores e sem estúdio, ao longo do segundo semestre de 2026.</p>
 <p>Cada roteiro traz o objetivo, o formato, a direção de cena, as falas, a legenda e o CTA, pronto para quem grava e para quem edita.</p>
 <ul class="toc">{toc}</ul>
 <div class="principios">
  <div><b>Escrito para quem grava</b>Falas curtas, que dão para decorar ou ler no teleprompter, e direção de cena simples para quem não é ator.</div>
  <div><b>Gravação em bloco</b>Os vídeos foram organizados para um único dia de gravação, em ordem de prioridade, com tempo estimado por formato.</div>
  <div><b>Um roteiro, vários usos</b>Textos genéricos ("seu condomínio") rodam na campanha residencial e na comercial; aberturas e fechamentos são reaproveitados em séries.</div>
  <div><b>Autoridade com leveza</b>Conteúdo técnico (legislação, seguro, convivência) intercalado com humor e bastidores, sempre com CTA claro.</div>
 </div>
</div>
{secoes_html}
{vlog}
</body></html>"""

(BASE / 'portfolio-roteiros.html').write_text(HTML, encoding='utf-8')
print('ok', total)
