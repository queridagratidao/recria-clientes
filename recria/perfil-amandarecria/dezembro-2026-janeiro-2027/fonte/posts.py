# Fonte única: textos dos cards, roteiros e legendas do @amandarecria
P=[];R=[];A={}
def add(**k):
    if k['k'].startswith('Reels'): R.append(k)
    elif k['k']=='Carrossel': A[k['d']]=k
F='Reels falado';H='Reels sem fala';C='Carrossel'
add(d='2026-12-28',dow='Seg',k=F,dur='30 segundos',pil='Autoridade',tema='3 perguntas antes de planejar 2027',cta='Salvar',
 slides=[dict(t='rtxt',bg='dark',h='Antes de planejar 2027, *responda isso*',s='3 perguntas sobre 2026')],
 fala='"Antes de planejar 2027, responde 3 perguntas sobre 2026.\n\nUm: de onde vieram os clientes que mais valeram a pena?\n\nDois: o que você fez o ano inteiro por obrigação e não trouxe nada?\n\nTrês: quem comprou de você uma vez e nunca mais recebeu uma mensagem sua?\n\nA primeira mostra onde insistir. A segunda, o que parar. E a terceira... talvez seja a sua primeira venda de janeiro."',
 cap='Planejamento bom começa olhando para trás. 👀\n\nAntes de abrir a planilha de 2027, responda com sinceridade: o que trouxe cliente, o que só cansou e quem ficou esquecido?\n\n📌 Salve e responda com calma, de preferência com um café do lado. Qual das três foi mais difícil?')
add(d='2026-12-29',dow='Ter',k=H,dur='8 segundos',pil='Humor',tema='"Ano que vem eu invisto em marketing"',cta='Enviar para alguém',obs='Só funciona em 29/12, por causa do "faltam 3 dias".',
 slides=[dict(t='rcal',h='"Ano que vem eu invisto em marketing"')],
 cena='Você olha para a câmera, olha o relógio e volta para a câmera.',tela='"Ano que vem eu invisto em marketing"\n\nEu, no dia 29 de dezembro: "então... faltam 3 dias"',
 cap='Ano que vem é sexta-feira, tá? 👀😅\n\n📲 Envie para quem está prometendo isso desde março.')
add(d='2027-01-01',dow='Sex',k='Foto',pil='Proximidade',tema='Não prometa postar todo dia',cta='Comentar',obs='Foto sugerida: a sua do tapete, que é leve e combina com o texto. Pode trocar por uma da virada.',
 slides=[dict(t='foto')],
 cap='Não prometa que este ano você vai postar todo dia.\n\nTalvez você consiga por uma semana. Aí chega um cliente, uma conta, um dia ruim... e a culpa aparece antes do resultado.\n\nEscolha uma coisa só, que caiba na sua semana mais corrida. Um post bem pensado. Cinco clientes antigos chamados pelo nome. Uma oferta explicada direito.\n\nConstância é o que você consegue repetir no dia cansado, não o que você promete no dia 1º. 💛\n\nQual é a sua uma coisa de 2027?')
add(d='2027-01-04',dow='Seg',k=C,pil='Autoridade',tema='Da ciência para o marketing',cta='Comentar',fix=1,obs='Bom para fixar: é a sua apresentação para quem chega agora.',
 slides=[dict(t='capa',f='a',h='Eu saí da ciência e fui para o *marketing*',s='E levei o método comigo'),
 dict(t='txt',bg='cream',h='Sim, você leu certo',b='Sou formada em *Engenharia Bioquímica*, com mestrado em *Biologia Celular e Molecular*.\n\nE hoje eu ajudo negócios a vender.'),
 dict(t='txt',bg='dark',h='Na ciência, "eu acho" não fecha pesquisa',b='Você levanta uma hipótese, testa, mede e só depois conclui.'),
 dict(t='list',bg='cream',h='No marketing, eu trabalho igual',l=[['Hipótese','quem compra e por quê'],['Teste','uma mudança por vez'],['Medida','venda, não só curtida']]),
 dict(t='num',bg='wine',n='+8',u='anos',b='Copy, tráfego, redes sociais, CRM e estratégia.\n\nDe marcas conhecidas no Brasil inteiro a negócios locais.'),
 dict(t='txt',bg='dark',h='O que os dois mundos têm em comum?',b='*Achismo custa caro.*',big=1),
 dict(t='cta',f='a',h='Prazer, eu sou a *Amanda*',b='E você, o que fazia antes do que faz hoje?',p='Me conta nos comentários')],
 cap='O que bioquímica tem a ver com marketing? Para mim, tudo: observar, testar, medir e ter humildade para mudar de ideia quando o resultado mostra outra coisa. 🔬\n\nSe você chegou agora, é assim que eu trabalho por aqui.\n\nMe conta nos comentários: qual foi a sua virada de carreira?')
add(d='2027-01-06',dow='Qua',k=H,dur='8 segundos',pil='Humor',tema='A pasta "2027_agora_vai_FINAL"',cta='Comentar',
 slides=[dict(t='rpasta',h='Meu planejamento de 2027 até agora:')],
 cena='Você digitando concentrada, para, respira fundo e encara a câmera.',tela='Todo mundo já com o planejamento de 2027 pronto.\n\nEu escolhendo o nome da pasta: "2027_agora_vai_FINAL"',
 cap='A pasta está linda. O planejamento a gente vê amanhã. 🤡\n\nEm que fase está o seu: pronto, na metade ou no nome da pasta?')
add(d='2027-01-08',dow='Sex',k=F,dur='30 segundos',pil='Proximidade',tema='O que eu olho antes de anunciar',cta='Diagnóstico no link da bio',
 slides=[dict(t='rtxt',bg='wine',h='Não anuncie antes de *olhar isso*',s='3 pontos do seu perfil')],
 fala='"Antes de colocar um real em anúncio, eu olho 3 coisas no seu perfil.\n\nUm: a bio. Em 5 segundos eu entendo o que você vende e para quem?\n\nDois: os últimos posts. Quem chega pelo anúncio encontra um perfil vivo ou abandonado?\n\nTrês: o caminho da compra. Está claro onde clicar e o que acontece depois?\n\nSe uma dessas falhar, o anúncio só leva mais gente para ver o problema."',
 cap='Anúncio aumenta o que já existe. Inclusive o que está confuso. 👀\n\n📌 Salve e confira os 3 pontos no seu perfil.\n\n👉 Quer que eu olhe com você? O Diagnóstico Recria está no link da bio.')
add(d='2027-01-11',dow='Seg',k=C,pil='Autoridade',tema='R$ 1,2 milhão em 3 meses, sem tráfego pago',cta='Comentar DIAGNÓSTICO',obs='O case já saiu como carrossel. Aqui o foco é o que você enxergou e decidiu.',
 slides=[dict(t='num',bg='dark',n='R$ 1,2',u='milhão em 3 meses',b='Sem um real de tráfego pago.\n\n*O dinheiro já estava lá dentro.*',cover=1),
 dict(t='txt',bg='cream',h='4 anos de mercado e uma base cheia de clientes',b='Só que o e-commerce falava com eles apenas para empurrar promoção.\n\nA mesma, para todo mundo.'),
 dict(t='txt',bg='dark',h='A melhor ação até ali tinha rendido cerca de R$ 10 mil',b='A conclusão fácil seria "essa base não compra".\n\nEu desconfiei de outra coisa: *ela não estava sendo ouvida.*'),
 dict(t='list',bg='cream',h='Então eu separei as pessoas',l=[['Recência','quem comprou há pouco e quem sumiu'],['Frequência','quem compra sempre'],['Preferência','do que cada um gosta'],['Ticket médio','quanto costuma gastar']]),
 dict(t='bars',bg='wine',h='E cada grupo passou a receber uma conversa diferente'),
 dict(t='txt',bg='dark',h='O que serve para qualquer negócio',b='Antes de procurar gente nova, olhe para quem *já confiou em você.*',big=1),
 dict(t='list',bg='cream',h='Faça hoje, até no caderno',l=[['Lista 1','comprou há pouco'],['Lista 2','sumiu'],['Lista 3','compra sempre']],b='Uma mensagem diferente para cada uma.'),
 dict(t='cta',bg='dark',h='Quer saber por onde começar no *seu negócio?*',b='Comente a palavra aqui embaixo',p='DIAGNÓSTICO')],
 cap='Esse resultado veio de uma base construída em 4 anos, então não é promessa de número para ninguém. O que dá para copiar é o raciocínio. 💛\n\nCliente antigo já passou pela parte mais difícil, que é confiar em você. Por que ele costuma ser o último a ser lembrado?\n\nMe conta: quando foi a última vez que você chamou um cliente antigo sem oferta nenhuma?\n\n👉 Quer um direcional? Comente DIAGNÓSTICO e eu te envio no direct.')
add(d='2027-01-13',dow='Qua',k=H,dur='10 segundos',pil='Humor',tema='"Mas não foi a IA que fez?"',cta='Marcar alguém',obs='Continuação do Reels do Claude, o mais visto do perfil (1,3 mil visualizações).',
 slides=[dict(t='ria',h='"Ah, mas não foi a IA que fez?"')],
 cena='Você de braços cruzados encarando o notebook, balançando a cabeça em "não".',tela='"Ah, mas não foi a IA que fez?"\n\nEu e o Claude, na versão 14, discutindo por causa de uma vírgula:',
 cap='A fusão continua firme. Mas quem manda na vírgula sou eu. 🤣\n\nMarque aquela pessoa que também discute com a IA como se fosse colega de trabalho.')
add(d='2027-01-15',dow='Sex',k=F,dur='35 segundos',pil='Proximidade',tema='O que existe por trás do "vou pensar"',cta='Salvar',
 slides=[dict(t='rtxt',bg='dark',h='O que existe por trás do *"vou pensar"*',s='E a pergunta que eu faço')],
 fala='"Quando o cliente diz \'vou pensar\', muitas vezes ele não vai pensar. Ele ficou com uma dúvida e não quis te falar.\n\nTalvez não tenha entendido o que recebe. Talvez esteja com medo de errar de novo. Ou não viu motivo para decidir agora.\n\nE o que muita gente faz? Dá desconto. Só que desconto não responde dúvida.\n\nDa próxima vez, experimenta perguntar: \'claro, o que faltou ficar claro para você?\'\n\nE aí... silêncio. Deixa a pessoa falar."',
 cap='Desconto dado na hora errada pode até aumentar a insegurança. A pessoa pensa: "ué, então dava para ser mais barato?" 👀\n\n📌 Salve essa pergunta para a próxima conversa.\n\nQual é a frase que você mais escuta antes do cliente sumir?')
add(d='2027-01-18',dow='Seg',k=C,pil='Autoridade',tema='300 seguidores e preciso vender este mês',cta='Salvar',obs='O card 2 mostra que o seu perfil tem pouco mais de 300 seguidores (hoje são 333). Se preferir, tire esse card.',
 slides=[dict(t='capa',f='a2',h='300 seguidores e preciso *vender este mês*',s='O que eu faria, na ordem'),
 dict(t='txt',bg='dark',h='Falo de um lugar bem real',b='Este perfil tem pouco mais de 300 seguidores.\n\nE número de seguidor *não paga boleto.*'),
 dict(t='step',bg='cream',n='1',h='Primeiro, a bio',b='O que eu vendo, para quem e onde clicar.\n\nSe precisar de explicação, está confuso.'),
 dict(t='step',bg='wine',n='2',h='Uma lista com 20 nomes',b='Quem já comprou, quem pediu preço, quem elogiou.\n\nUma mensagem para cada um, pelo nome. Nada de texto copiado.'),
 dict(t='step',bg='cream',n='3',h='Uma oferta só',b='Quem recebe dez opções talvez não escolha nenhuma.'),
 dict(t='step',bg='dark',n='4',h='Três posts na semana',b='Um responde uma dúvida.\nUm mostra o trabalho acontecendo.\nUm convida para comprar.'),
 dict(t='step',bg='wine',n='5',h='Anúncio? Só agora',b='Quando eu já sei qual conversa vende, vale pagar para ter mais dela.'),
 dict(t='cta',bg='dark',h='Comece pelos *20 nomes*',b='Talvez seja a parte mais pulada. E são pessoas que já sabem quem você é.',p='Salve para fazer hoje')],
 cap='Perfil pequeno tem uma vantagem que perfil grande perdeu: dá para conversar com cada pessoa. 💛\n\n📌 Salve e faça a lista ainda hoje. Depois volta aqui e me conta quantas pessoas responderam.')
add(d='2027-01-20',dow='Qua',k=H,dur='10 segundos',pil='Humor',tema='"Quanto custa?" e some',cta='Comentar',
 slides=[dict(t='rchat',h='Um romance em três atos')],
 cena='Você sorrindo ao ler o celular. O sorriso vai sumindo devagar.',tela='"Oi, quanto custa?"\n\n*você responde com todo carinho*\n\nvisualizado ✓✓',
 cap='Se a pessoa só pergunta o preço, talvez ela ainda não tenha entendido o valor. E isso começa bem antes do direct.\n\nO que você responde quando perguntam só "quanto custa?" 👇🏼')
add(d='2027-01-22',dow='Sex',k=F,dur='35 segundos',pil='Proximidade',tema='O que o yoga me ensinou sobre vendas',cta='Comentar',obs='Junta os seus dois mundos: marketing e yoga.',
 slides=[dict(t='rtxt',bg='wine',s='E não é sobre postura',h='O que o yoga me ensinou sobre *vendas*')],
 fala='"Além do marketing, eu dou aula de yoga. E uma coisa vale para os dois.\n\nNinguém chega na primeira aula e já faz a postura mais difícil. Tem um caminho. Primeiro a pessoa respira, depois entende o próprio corpo, depois confia.\n\nCom cliente é igual. Só que muita gente quer a postura mais difícil no primeiro contato: \'oi, compra de mim\'.\n\nPrimeiro deixa a pessoa te conhecer. Depois, confiar. A venda vem com muito menos força."',
 cap='Vender com leveza não é vender menos. É parar de pular etapa. 🧘🏽‍♀️\n\nEm qual parte você costuma acelerar: na apresentação, na conversa ou na oferta?')
add(d='2027-01-25',dow='Seg',k=C,pil='Autoridade',tema='O que eu não deixo na mão da IA',cta='Salvar',
 slides=[dict(t='txt',bg='wine',h='Eu uso IA no meu trabalho',b='E tem *3 coisas* que eu nunca deixo na mão dela.',cover=1),
 dict(t='txt',bg='cream',h='O problema não é usar IA',b='É abrir a conversa, escrever "faz um post" e publicar o que vier.'),
 dict(t='list',bg='dark',h='O que eu levo pronto',l=[['Pessoa','quem compra de verdade'],['Dor','nas palavras do cliente'],['Ação','o que a pessoa faz depois de ler']]),
 dict(t='list',bg='cream',h='O que eu deixo com ela',l=[['Organizar','ideias soltas'],['Variar','títulos e versões'],['Revisar','o que ficou confuso']]),
 dict(t='list',bg='wine',h='O que eu não deixo',l=[['1','decidir o meu posicionamento'],['2','inventar resultado'],['3','contar uma história que não é minha']]),
 dict(t='txt',bg='cream',h='Um teste rápido',b='Troque o seu nome pelo do concorrente.\n\nSe o texto ainda servir, *está genérico.*'),
 dict(t='cta',bg='dark',h='IA economiza tempo. *Pensar* continua com você',b='Faça o teste no seu último post',p='Salve para usar depois')],
 cap='A fusão com o Claude funciona porque eu chego sabendo o que quero dizer. 🤣\n\n📌 Salve o teste do card 6. O seu último post passaria?')
add(d='2027-01-27',dow='Qua',k=H,dur='8 segundos',pil='Humor',tema='"É só uma dúvida rápida"',cta='Enviar para alguém',
 slides=[dict(t='rcall',h='"É só uma dúvida rápida"')],
 cena='Você no telefone, sorrindo. Corte: a mesma cena, com você deitada na mesa e o telefone ainda no ouvido.',tela='"É só uma dúvida rápida"\n\nMinuto 47:',
 cap='E no final: "tá, vou ver aqui e te falo". 🫠\n\n📲 Envie para quem precisa aprender a cobrar pela consultoria.')
add(d='2027-01-29',dow='Sex',k=F,dur='30 segundos',pil='Proximidade',tema='Dois caminhos para vender em 2027',cta='Link da bio',
 slides=[dict(t='rfoto',f='a',h='Dois caminhos para *vender em 2027*')],
 fala='"Janeiro está acabando. E o seu marketing, saiu da pasta?\n\nSe ainda não, existem dois caminhos comigo.\n\nNo primeiro, eu te direciono: a gente olha o seu negócio, define o que fazer e você executa.\n\nNo segundo, eu faço por você.\n\nQual é o melhor? Depende do seu tempo e do seu momento. E se eu achar que ainda não é hora de investir, eu vou te falar.\n\nOs dois estão no link da minha bio."',
 cap='Você não precisa resolver o ano inteiro agora. Só precisa saber qual é o próximo passo. 💛\n\n👉 Os dois caminhos estão no link da bio.')

# ---------- feed diário ----------
E='Estático'
def post(d,k,obj,tema,slides,cap,cta,**x): P.append(dict(d=d,k=k,pil=obj,tema=tema,slides=slides,cap=cap,cta=cta,**x))
CO,SE,CP,VE='Comentar','Seguir','Compartilhar','Comprar'
def velho(d,obj,cta,cap,**x):
    a=A[d]; P.append(dict(a,pil=obj,cta=cta,cap=cap,**x))

post('2026-12-25',E,CO,'Papai Noel tem o melhor CRM do mundo',[dict(t='natal',h='O Papai Noel tem o melhor *CRM* do mundo',l=[['Cliente','Você'],['Último contato','25 de dezembro'],['Frequência','Todo ano, sem falhar'],['Preferência','Está na cartinha'],['Comportamento','Melhor pular essa']])],
'Pensa comigo: ele sabe o seu nome, lembra do que você pediu, volta todo ano e nunca mandou "oi, sumida" com cupom de 10%. 🎅🏼\n\nIsso é cuidar de cliente. O trenó é só a logística. 😂\n\nFeliz Natal! Que não falte gente querida, comida boa e um descanso do WhatsApp.\n\nAgora me conta: no campo "comportamento", o que o Papai Noel anotou sobre você este ano? 👇🏼','O que ele anotou sobre você?',obs='Para postar hoje. Sem foto, só ilustração.')
post('2026-12-28',E,CP,'3 mensagens antes da virada',[dict(t='msgs',bg='cream',h='3 mensagens para mandar *antes da virada*',l=[['Para quem comprou','Obrigada por confiar em mim este ano.'],['Para quem te indicou','Você me ajudou mais do que imagina.'],['Para quem disse não','Espero que esteja tudo bem por aí. Feliz ano novo!']])],
'Nenhuma delas tem oferta. E é por isso que funcionam tão bem para aproximar. 💛\n\nEscolha uma pessoa de cada grupo e mande hoje, com o nome dela e do seu jeito. Leva cinco minutos.\n\n📲 Envie este post para quem também vive de atender gente e ainda dá tempo de agradecer.','Enviar para alguém')
post('2027-01-01',E,CO,'Feliz Ano Novo',[dict(t='ano',h='Que você venda sem precisar *virar outra pessoa*')],
'Meu desejo para você neste ano é simples: que o seu negócio cresça sem você ter que virar personagem. 🥂\n\nSem copiar o jeito do outro. Sem gritar mais alto. Com o seu tom, o seu ritmo e as pessoas certas chegando.\n\nFeliz Ano Novo! Escreve aqui uma palavra para o seu 2027. Eu vou ler todas. 💛','Escrever a palavra do ano')
post('2027-01-02',E,SE,'Para quem é este perfil',[dict(t='check',bg='wine',h='Este perfil é para você que...',l=['é bom no que faz, mas trava na hora de divulgar','quer vender sem parecer que está empurrando','está cansado de fórmula que serve para todo mundo'],b='Se marcou um, *fica por aqui.*')],
'Se você se reconheceu em algum desses, prazer, eu sou a Amanda. 👋🏼\n\nAqui eu falo de marketing, neuromarketing e vendas do jeito que eu gostaria que tivessem me explicado: simples e sem promessa mágica. A partir de agora, de segunda a sábado.\n\n👉 Me siga para não perder. E, se quiser adiantar, tem material gratuito no link da bio.','Seguir')
S5='\n\n'
velho('2027-01-04',SE,'Seguir','O que bioquímica tem a ver com marketing? Para mim, tudo: observar, testar, medir e ter humildade para mudar de ideia quando o resultado mostra outra coisa. 🔬\n\nSe você chegou agora, é assim que eu trabalho por aqui.\n\n👉 Me siga para acompanhar. Tudo o que eu ofereço, do gratuito ao acompanhamento, está no link da bio.')
P[-1]['slides'][-1]['p']='Me siga por aqui'
post('2027-01-05',E,CO,'Complete a frase',[dict(t='fill',bg='cream',h='Em 2027, o meu negócio vai parar de',b='Responda nos comentários')],
'Todo mundo fala do que vai começar. Eu quero saber do que você vai parar. 👀\n\nVale tudo: parar de dar desconto por medo, de responder cliente à meia-noite, de sumir do Instagram por três semanas...\n\nCompleta aqui embaixo. 👇🏼\n\nE, se a resposta for "parar de improvisar", o link da bio tem por onde começar.','Completar a frase')
post('2027-01-06',C,CP,'5 frases que afastam o cliente',[
 dict(t='txt',bg='dark',h='5 frases que afastam o cliente *sem você perceber*',b='E o que dizer no lugar delas.',cover=1),
 dict(t='swap',bg='cream',a='Qualquer dúvida, estou à disposição.',z='Quer que eu te explique como funciona a entrega?'),
 dict(t='swap',bg='wine',a='Temos os melhores preços.',z='Isso aqui inclui tudo para você não gastar de novo depois.'),
 dict(t='swap',bg='cream',a='Chama no direct para saber o valor.',z='Custa a partir de tanto. Me conta o que você precisa e eu te passo o certo.'),
 dict(t='swap',bg='dark',a='Você ainda tem interesse?',z='Lembrei de você: isso aqui resolve aquilo que você me contou.'),
 dict(t='swap',bg='cream',a='Atendemos todos os públicos.',z='Eu trabalho com quem está nesta fase aqui. É o seu caso?'),
 dict(t='cta',bg='wine',h='O cliente quer ser *entendido*',b='Antes de ser convencido.',p='Envie para quem atende com você')],
'Nenhuma dessas frases é errada. Elas só deixam o trabalho todo para o cliente. 👀\n\nQuando você troca o genérico por algo específico, a pessoa sente que tem alguém do outro lado prestando atenção.\n\n📲 Envie para quem responde o WhatsApp do seu negócio.\n\nPara ir além, meus materiais estão no link da bio.','Enviar para alguém')
post('2027-01-07',E,VE,'Olhe o seu perfil como cliente',[dict(t='prod',bg='dark',h='Quando você olhou o seu perfil *como cliente* pela última vez?',nome='Checklist de Revisão do *Instagram*',tag='gratuito',b='Baixe no link da bio')],
'Faz um teste: abra o seu perfil e finja que você nunca viu aquele negócio. Em 5 segundos, dá para saber o que você vende? E o que fazer para comprar? 👀\n\nA gente se acostuma tanto com o próprio perfil que para de enxergar o que está confuso.\n\nPor isso eu montei o Checklist de Revisão do Instagram, para você conferir ponto por ponto. É gratuito.\n\n🔗 Está no link da bio.','Checklist gratuito no link da bio',prod='Checklist de Revisão do Instagram')
post('2027-01-08',C,CO,'Qual destas travas é a sua?',[
 dict(t='txt',bg='wine',h='Qual destas *4 travas* é a sua?',b='Descubra e comente o número.',cover=1),
 dict(t='step',bg='cream',n='1',h='Nunca sei o que postar',b='*Primeiro passo:* anote as 5 perguntas que mais te fazem. Cada resposta é um post.'),
 dict(t='step',bg='dark',n='2',h='Posto e ninguém responde',b='*Primeiro passo:* termine com uma pergunta fácil, que a pessoa responda em uma palavra.'),
 dict(t='step',bg='cream',n='3',h='Perguntam o preço e somem',b='*Primeiro passo:* antes do valor, pergunte o que a pessoa quer resolver.'),
 dict(t='step',bg='wine',n='4',h='Compram uma vez e não voltam',b='*Primeiro passo:* mande uma mensagem 7 dias depois, só para saber como foi.'),
 dict(t='cta',bg='dark',h='1, 2, 3 ou *4?*',b='Comente o número. Eu respondo com mais uma ideia para o seu caso.',p='Comente a sua trava')],
'Talvez você tenha mais de uma. Escolha a que mais pesa hoje. 💛\n\nResolver uma trava por vez costuma ser mais leve do que tentar arrumar tudo na mesma semana.\n\nComenta o número aqui embaixo e me conta o que você vende. 👇🏼\n\nSe quiser que a gente olhe o seu caso com calma, o Diagnóstico Recria está no link da bio.','Comentar o número',obs='Você promete responder. Reserve uns minutos no dia para os comentários.')
post('2027-01-09',E,CP,'Desconto ou certeza?',[dict(t='frase',bg='cream',h='Nem todo cliente que pede desconto quer *pagar menos*',b='Às vezes ele só quer ter certeza.')],
'Quando alguém pede desconto, talvez a pergunta de verdade seja: "e se eu me arrepender?" 👀\n\nAntes de mexer no preço, experimente mexer na segurança: explique o que está incluído, mostre como funciona e conte o que acontece depois da compra.\n\n📲 Envie para aquela pessoa que baixa o preço antes mesmo do cliente pedir.\n\nMais conteúdo e materiais no link da bio.','Enviar para alguém')
velho('2027-01-11',VE,'Diagnóstico no link da bio','Esse resultado veio de uma base construída em 4 anos, então não é promessa de número para ninguém. O que dá para copiar é o raciocínio. 💛\n\nCliente antigo já passou pela parte mais difícil, que é confiar em você. Por que ele costuma ser o último a ser lembrado?\n\nSe você quer entender onde está o dinheiro parado no seu negócio, eu faço isso com você no Diagnóstico Recria, uma consultoria online individual.\n\n🔗 Está no link da bio.',prod='Diagnóstico Recria')
P[-1]['slides'][-1].update(b='No Diagnóstico Recria, eu olho o seu caso com você.',p='Link da bio')
post('2027-01-12',E,SE,'Postar mais não resolve',[dict(t='frase',bg='dark',h='Postar mais não resolve uma mensagem *confusa*',b='Só espalha a confusão mais rápido.')],
'Antes de aumentar a quantidade, vale conferir três coisas: está claro o que você vende? Para quem? E o que a pessoa faz se quiser comprar? 🤎\n\nCom isso resolvido, um post já trabalha por vários.\n\n👉 Me siga: de segunda a sábado eu trago um jeito mais simples de divulgar e vender. Os materiais estão no link da bio.','Seguir')
post('2027-01-13',C,CP,'3 estudos que explicam o seu cliente',[
 dict(t='txt',bg='dark',h='3 estudos que ajudam a entender *por que o cliente compra*',b='Ou some.',cover=1),
 dict(t='est',bg='cream',h='O que é fácil de ler parece mais verdadeiro',b='Frases escritas com bom contraste foram julgadas verdadeiras com mais frequência.',s='Reber e Schwarz, 1999',u='Letra legível, frase curta, uma ideia por post.'),
 dict(t='est',bg='wine',h='Perder pesa mais do que ganhar',b='A dor de perder um valor costuma ser sentida com mais força do que o prazer de ganhar o mesmo valor.',s='Kahneman e Tversky, 1979',u='Mostre o que a pessoa deixa de perder, sem assustar.'),
 dict(t='est',bg='cream',h='O familiar ganha simpatia',b='Ver algo repetidas vezes, mesmo sem prestar atenção, tende a aumentar o quanto gostamos daquilo.',s='Zajonc, 1968',u='Repita cores, tom e mensagem. Você cansa antes do público.'),
 dict(t='cta',bg='dark',h='Ciência não substitui *conversa*',b='Mas ajuda a entender o que acontece do outro lado da tela.',p='Envie para quem vende')],
'Isso é neuromarketing na prática: menos truque e mais respeito pelo jeito que as pessoas decidem. 🧠\n\nNenhum estudo garante venda. Mas eles ajudam a parar de decidir só no achismo.\n\n📲 Envie para alguém que vende e adora entender o porquê das coisas.\n\nO que eu ensino e faço está no link da bio.','Enviar para alguém')
post('2027-01-14',E,CO,'100 curtidas ou 3 mensagens?',[dict(t='vs',a=['100','curtidas'],z=['3','mensagens no direct'],h='O que você prefere hoje?')],
'Sem resposta certa. Mas a sua escolha diz muito sobre o momento do seu negócio. 👀\n\nCurtida mostra que a pessoa viu. Mensagem mostra que ela quis conversar.\n\nQual você escolhe: curtidas ou mensagens? E por quê? 👇🏼\n\nSe a resposta for mensagens, tem material para te ajudar no link da bio.','Escolher um lado')
post('2027-01-15',C,CO,'Eu reescrevo a sua frase',[
 dict(t='txt',bg='cream',h='Me manda a sua frase e eu *reescrevo*',b='Veja como uma mudança pequena faz a pessoa sentir.',cover=1),
 dict(t='swap',bg='dark',a='Temos bolo de pote.',z='Aquele bolo que você esconde no fundo da geladeira.',r=1),
 dict(t='swap',bg='cream',a='Aulas de inglês para adultos.',z='Para quem entende tudo, mas trava na hora de falar.',r=1),
 dict(t='swap',bg='wine',a='Fazemos sua contabilidade.',z='Você cuida do cliente. Do prazo do imposto, cuido eu.',r=1),
 dict(t='txt',bg='cream',h='O que mudou?',b='Saiu o serviço. Entrou *a cena* que a pessoa já viveu.'),
 dict(t='cta',bg='dark',h='Agora é a *sua vez*',b='Escreva nos comentários a frase que você usa para vender.',p='Comente a sua frase')],
'Eu trabalho com copy há mais de 8 anos e essa ainda é a minha parte favorita: encontrar a cena que faz a pessoa pensar "sou eu". 🤎\n\nComenta a frase que você usa hoje para apresentar o seu produto ou serviço. Eu devolvo uma sugestão para as 10 primeiras. 👇🏼\n\nE, para quem quer criar as próprias, tem material no link da bio.','Comentar a frase',obs='Coloquei um limite de 10 respostas para caber no seu tempo. Pode mudar.')
post('2027-01-16',E,VE,'Post bonito sem ser designer',[dict(t='prod',bg='wine',h='Você não precisa ser *designer* para ter um post bonito',nome='Recria *Post*',tag='e-book',b='Está no link da bio')],
'Precisa de um caminho. 💛\n\nMuita gente boa deixa de postar porque acha que não leva jeito, passa uma hora escolhendo letra e desiste no meio.\n\nO Recria Post é um passo a passo para criar posts estáticos e carrosséis com ferramentas gratuitas e IA, mesmo começando do zero.\n\n🔗 Está no link da bio.','Recria Post no link da bio',prod='Recria Post')
velho('2027-01-18',CP,'Enviar para alguém','Perfil pequeno tem uma vantagem que perfil grande perdeu: dá para conversar com cada pessoa. 💛\n\n📲 Envie para quem está começando e acha que precisa de muito seguidor para vender.\n\nE, se quiser uma ajuda para revisar a bio, o checklist gratuito está no link da bio.')
P[-1]['slides'][-1]['p']='Envie para quem está começando'
post('2027-01-19',E,VE,'Quem passa o dedo na tela',[dict(t='prod',bg='cream',h='Quem passa na rua vê a sua loja. E quem *passa o dedo na tela?*',nome='Negócio Local no *Digital*',tag='e-book',b='Está no link da bio')],
'O seu negócio pode ser ótimo e, mesmo assim, invisível para quem mora a três quadras. 👀\n\nAntes de sair de casa, muita gente procura no celular. Se você não aparece, talvez a pessoa nem saiba que tinha essa opção.\n\nO Recria Negócio Local no Digital mostra como levar para a internet o que você já vende no balcão.\n\n🔗 Está no link da bio.','Negócio Local no link da bio',prod='Recria Negócio Local no Digital')
post('2027-01-20',C,SE,'5 conselhos que eu não dou',[
 dict(t='txt',bg='wine',h='5 conselhos de marketing que *eu não dou*',b='E o que eu digo no lugar.',cover=1),
 dict(t='swap',bg='cream',a='Poste todo dia, custe o que custar.',z='Poste no ritmo que você consegue manter.',r=2),
 dict(t='swap',bg='dark',a='Copie o que o concorrente faz.',z='Descubra por que o seu cliente escolheu você.',r=2),
 dict(t='swap',bg='cream',a='Dê desconto para fechar.',z='Descubra qual dúvida ficou sem resposta.',r=2),
 dict(t='swap',bg='wine',a='Anuncie que resolve.',z='Arrume a casa antes de chamar visita.',r=2),
 dict(t='swap',bg='cream',a='Fale com todo mundo.',z='Fale tão bem com um tipo de pessoa que ela se sinta citada.',r=2),
 dict(t='cta',bg='dark',h='Marketing pode ser *mais leve* que isso',b='É sobre isso que eu falo aqui.',p='Me siga para continuar')],
'Não é que esses conselhos nunca funcionem. É que eles costumam vir sem a pergunta mais importante: funciona para quem? 🤎\n\nO que serve para uma marca grande talvez só canse um negócio de uma pessoa.\n\n👉 Se você pensa parecido, me siga. O meu trabalho completo está no link da bio.','Seguir')
post('2027-01-21',E,CO,'O seu negócio em uma frase',[dict(t='proib',bg='cream',h='Me conta o seu negócio em *uma frase*',l=['qualidade','excelência','os melhores'],b='Só não vale usar:')],
'Desafio do dia. 😅\n\nEssas palavras não são ruins, só que todo mundo usa. Quando você tira, sobra o que é só seu.\n\nVou começar: eu ajudo quem é bom no que faz a ser lembrado na hora da compra.\n\nAgora você. 👇🏼 Aproveita para conhecer os vizinhos de comentário, vai que sai negócio.\n\nO resto do que eu faço está no link da bio.','Escrever a frase')
post('2027-01-22',C,VE,'Ninguém lembra da lista de serviços',[
 dict(t='txt',bg='dark',h='Ninguém lembra da sua *lista de serviços*',b='Mas lembra da sua história.',cover=1),
 dict(t='txt',bg='cream',h='"Faço bolos para festas"',b='Informa.\n\nE, em dois minutos, some da cabeça.'),
 dict(t='txt',bg='wine',h='"Ela pediu o mesmo bolo que a avó fazia"',b='*Essa a pessoa conta para alguém.*\n\nE conta junto quem fez.'),
 dict(t='list',bg='cream',h='Uma boa história de venda tem',l=[['Alguém','com quem o cliente se parece'],['Um problema','pequeno e real'],['Uma virada','em que o seu trabalho aparece']]),
 dict(t='txt',bg='dark',h='E precisa ser verdade',b='História inventada até prende.\n\nMas é a verdadeira que *sustenta a confiança.*'),
 dict(t='cta',bg='wine',h='Quer aprender a contar *as suas?*',b='Manual de Narrativas Atraentes Que Vendem',p='Link da bio')],
'Você provavelmente já tem boas histórias. Elas estão no áudio da cliente, no pedido estranho, no dia em que quase deu errado. 💛\n\nO Manual de Narrativas Atraentes Que Vendem é para transformar isso em conteúdo que aproxima e vende, sem parecer propaganda.\n\n🔗 Está no link da bio.\n\nQual foi a melhor história que um cliente já te deu?','Manual de Narrativas no link da bio',prod='Manual de Narrativas Atraentes Que Vendem')
post('2027-01-23',E,CP,'Marketing não é convencer',[dict(t='frase',bg='wine',h='Marketing não é convencer *todo mundo*',b='É ajudar a pessoa certa a se reconhecer.')],
'Quando a pessoa lê e pensa "nossa, sou eu", metade da conversa já aconteceu. 🤎\n\nPor isso, falar com menos gente às vezes traz mais resposta.\n\n📲 Envie para alguém que tem um trabalho lindo e ainda acha que precisa agradar todo mundo.\n\nMais por aqui e no link da bio.','Enviar para alguém')
velho('2027-01-25',SE,'Seguir','A fusão com o Claude funciona porque eu chego sabendo o que quero dizer. 🤣\n\nIA é ótima para ganhar tempo. Só não dá para terceirizar o que faz as pessoas escolherem você.\n\n👉 Me siga para ver como eu uso no dia a dia. E tem material sobre conteúdo com IA no link da bio.')
P[-1]['slides'][-1]['p']='Me siga por aqui'
post('2027-01-26',E,VE,'O que eu posto hoje?',[dict(t='prod',bg='dark',h='"O que eu posto hoje?" não precisa ser a pergunta de *toda manhã*',nome='Recria *Calendário* de Conteúdos',tag='e-book',b='Está no link da bio')],
'Decidir todo dia cansa mais do que fazer. 😮‍💨\n\nQuando o mês já está planejado, você abre o celular para postar, não para procurar ideia.\n\nO Recria Calendário de Conteúdos ajuda a montar 30 dias de conteúdo para o seu negócio e vem com planilha.\n\n🔗 Está no link da bio, na parte de e-books.','Calendário no link da bio',prod='Recria Calendário de Conteúdos')
post('2027-01-27',C,CO,'Caro ou mal explicado?',[
 dict(t='txt',bg='cream',h='O seu preço está caro ou *mal explicado?*',b='Responda 4 perguntas antes de baixar.',cover=1),
 dict(t='step',bg='wine',n='1',h='A pessoa sabe tudo o que está incluído?',b='O que é óbvio para você talvez nunca tenha sido dito.'),
 dict(t='step',bg='cream',n='2',h='Ela sabe o que acontece depois de pagar?',b='Prazo, etapas e quem ela chama se precisar.'),
 dict(t='step',bg='dark',n='3',h='Ela consegue comparar?',b='Sem referência, o cliente compara só pelo número.'),
 dict(t='step',bg='cream',n='4',h='Ela viu alguém parecido comprando?',b='Uma história real responde dúvidas que o preço não responde.'),
 dict(t='cta',bg='wine',h='Respondeu "não" para alguma?',b='Talvez o preço não seja o problema.',p='Comente: caro ou mal explicado')],
'Às vezes o preço está mesmo fora do lugar. Mas vale conferir a explicação antes de mexer nele. 👀\n\nComenta aqui: hoje, o seu está caro ou mal explicado? 👇🏼\n\nSe quiser olhar isso comigo, o Diagnóstico Recria está no link da bio.','Comentar: caro ou mal explicado')
post('2027-01-28',E,SE,'O perfil é a sua sala de espera',[dict(t='frase',bg='dark',h='O seu perfil é a *sala de espera* do seu negócio',b='A pessoa olha em volta antes de decidir se fica.')],
'Nem todo seguidor vira cliente. Mas muito cliente dá uma olhada no seu perfil antes de chamar. 👀\n\nO que ele encontra hoje: gente, movimento e resposta? Ou um último post de meses atrás?\n\n👉 Me siga para deixar essa sala mais acolhedora, um post por vez. O checklist gratuito para revisar o seu perfil está no link da bio.','Seguir')
post('2027-01-29',C,CP,'Antes de contratar alguém para o seu marketing',[
 dict(t='txt',bg='wine',h='Vai contratar alguém para o seu *marketing?*',b='Faça estas 5 perguntas antes. Inclusive para mim.',cover=1),
 dict(t='step',bg='cream',n='1',h='As contas ficam no meu nome?',b='Página, anúncios e site precisam ser seus.'),
 dict(t='step',bg='dark',n='2',h='O que você vai medir?',b='Curtida é um sinal. Conversa e venda são outros.'),
 dict(t='step',bg='cream',n='3',h='Com que frequência eu recebo retorno?',b='Combine o dia e o formato antes de começar.'),
 dict(t='step',bg='wine',n='4',h='O que você não promete?',b='Desconfie de garantia de resultado com data marcada.'),
 dict(t='step',bg='cream',n='5',h='O que você precisa de mim?',b='Bom marketing não se faz sem o dono do negócio.'),
 dict(t='cta',bg='dark',h='Quem trabalha sério *gosta* dessas perguntas',b='Guarde para a próxima reunião.',p='Envie para quem vai contratar')],
'Eu trabalho com isso e adoro quando o cliente chega perguntando. A conversa já começa mais clara. 🤝🏼\n\n📲 Envie para alguém que está prestes a contratar social media, gestor de tráfego ou agência.\n\nE, se quiser fazer essas perguntas para mim, é só chamar pelo link da bio.','Enviar para alguém')
post('2027-01-30',E,VE,'Eu te direciono ou faço por você',[dict(t='cam',h='Dois caminhos para fazer o seu marketing *andar comigo*',a=['Eu te direciono',['Diagnóstico Recria','Comunidade Recria Business','Mentoria Recria']],z=['Eu faço por você',['Anúncios no Instagram','Social media','Tráfego pago']],b='Tudo no link da bio')],
'Janeiro foi embora. E o seu marketing, saiu da pasta? 👀\n\nSe você tem tempo e quer aprender, eu te direciono: diagnóstico, comunidade ou mentoria.\n\nSe falta tempo, eu e a Recria fazemos por você: anúncios, social media e tráfego.\n\nNão sabe qual é o seu caso? Me chama e a gente descobre junto. E, se eu achar que ainda não é hora de investir, eu vou te falar.\n\n🔗 Os dois caminhos estão no link da bio.','Dois caminhos no link da bio',prod='Serviços, Diagnóstico, Comunidade e Mentoria')

import datetime
for p in P+R:
    dt=datetime.date.fromisoformat(p['d']); p['dow']=['Seg','Ter','Qua','Qui','Sex','Sáb','Dom'][dt.weekday()]
    p['pasta']=p['d'][8:]+'-'+p['d'][5:7]+'-'+({'Carrossel':'carrossel','Estático':'estatico'}.get(p['k'],'reels-capa'))
P.sort(key=lambda p:p['d'])
