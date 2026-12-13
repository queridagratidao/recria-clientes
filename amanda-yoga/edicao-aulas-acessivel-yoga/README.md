# Edição das aulas novas do Acessível Yoga (provisório) — padrão v2 (dez/2026)

**Provisório:** vale só para as aulas gravadas antes de a Amanda pintar a parede branca e fechar o buraco da parede rosa. Depois da reforma, a edição fica mais simples (sem limpeza de parede).

**Padrão atual = v2**, usado nas aulas de Cobra, Dançarino, Cachorro olhando para baixo, Cachorro olhando para cima e Golfinho (todas aprovadas pela Amanda). A parte "v1" lá embaixo é histórica.

## Prompt para usar numa conversa nova

Copie e cole na conversa, trocando os nomes:

```
Edite estas aulas do Acessível Yoga usando o padrão v2 salvo no GitHub:
repositório queridagratidao/recria-clientes, pasta amanda-yoga/edicao-aulas-acessivel-yoga
(leia o README.md e use os scripts de scripts/ e scripts/aulas/, com os exemplos de cfg).

Vídeos (já convertidos no HandBrake, Fast 1080p30, na pasta D:\QGY\fotos AY\final):
- <arquivo 1> → <nome em sânscrito> / <nome em português>
- <arquivo 2> → ...

Mesmo padrão das últimas: limpar TV, janela, placa branca no buraco da parede rosa, parede branca;
título digitando ~20 s; benefícios mais à frente (20–30 s); zoom suave com esquema de alinhamento
quando eu monto a postura; voz com volume aumentado; som de digitação baixo.
Pontos específicos desta aula: <ex.: em 2:20 tag "passo 1"..., cortar de 3:47 a 3:59...>
```

## O que a edição faz (v2)

| Item | Como fica |
| --- | --- |
| TV | Tela escura e limpa, sem reflexo e sem as marcas do plástico, inclusive a borda de cima |
| Janela | Vidros com menos brilho (dehaze leve) |
| Buraco da parede rosa | Placa branca lisa, igual à tomada ao lado mas sem furos, bordas retas; mão/braço/perna passam **na frente**; textos ficam por cima |
| Parede branca | Descascado em volta da tomada e pontinhos escuros removidos; tomada inteira |
| Título | 2 linhas brancas centralizadas na parede rosa (Open Sans): sânscrito / português. Digita em 3 s, **fica 20 s**, some. Começa ~0:30 do original (ou logo após o início do corte se a aula começar depois) |
| Benefícios | Lista "Benefícios" com marcadores na parede rosa (x=40, y=512), digitando em 4 s, **fica 25 s**, num momento em que ela está ajoelhada/em pé falando (não durante a postura) |
| Esquemas didáticos | Zoom suave (1.2–1.3x, rampas de ~1 s) enquanto ela monta a postura; etiquetas escuras translúcidas com texto branco e setas amarelas (ACC 255,209,102) apontando o que ativa, sobe, desce, alinha; título da cena no topo ("COBRA · Bhujangasana"). Depois volta ao normal |
| Tags laterais | Caixa de texto na parede rosa (x=40, y≈540) sem zoom: passos ("Passo 1…", "Passo 2…"), adaptações, explicações |
| Voz | `highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11` (o áudio original fica em ~-37 LUFS, muito baixo) |
| Som de digitação | Toca no título e nos benefícios, **volume=1.6 depois da voz normalizada** (≈11 dB abaixo da voz). Na v1 estava alto demais |
| Corte | Começa 1–2 s antes do "Namastê" e termina 1 s depois do tchau. Trechos ruins no meio (ex.: crise alérgica) saem com `CUTS` |
| Saída | MP4 1080p, CRF 23, ~55–90 MB para 6–9 min |

## Fluxo de trabalho (Claude)

Setup na workspace (uma vez por conversa):

```bash
git clone https://github.com/queridagratidao/recria-clientes /home/claude/recria-clientes
G=/home/claude/recria-clientes/amanda-yoga/edicao-aulas-acessivel-yoga
mkdir -p /home/claude/fonts /home/claude/aulas
cp $G/fonts/OpenSans-Regular.ttf /home/claude/fonts/
cp $G/scripts/bp.py $G/scripts/typetext.py $G/scripts/didatico.py /home/claude/
cp $G/scripts/aulas/*.py $G/scripts/aulas/go.sh /home/claude/aulas/
# o go.sh espera o som em /home/claude/recria-clientes/recursos-compartilhados/sons/som-digitacao-teclado.mp3 (já vem no clone)
```

Para cada aula (pasta `/home/claude/aulas/<nome>`):

1. Ver a pasta `D:\QGY\fotos AY\final` com `device_list_dir`; o arquivo está pronto quando o tamanho para de crescer. `device_stage_files` (limite 400 MB).
2. `ln -sf "<stagedPath>" in.mp4`; fala: `ffmpeg -i in.mp4 -vn -af "highpass=f=120,lowpass=f=4000,silencedetect=n=-38dB:d=1.5" -f null -` (1º `silence_end` = início da fala; último `silence_start` = fim). SS = início − 1.5, TO = fim + 1.0.
3. `mkdir pf && ffmpeg -i in.mp4 -vf fps=1/2 -q:v 2 pf/g_%03d.jpg`, plate = mediana dos quadros, `python3 ../assets_base.py` (gera assets.pkl). Conferir enquadramento com `cv2.phaseCorrelate` contra uma plate antiga (< 2 px = mesmo enquadramento da sala).
4. Folha de contato (1 quadro a cada 4 s, depois a cada 1–2 s nos trechos das posturas) para achar quando ela monta cada postura e quando está falando parada (lugar dos benefícios).
5. Quadro em resolução cheia com grade (linhas a cada 50/100 px com coordenadas) para posicionar as setas nos pontos do corpo.
6. Escrever `cfg.py` (ver `scripts/aulas/exemplos/`): `SS, TO`, `CUTS` opcional, `TITLE = title([...], t0)`, `BEN = ben('Benefícios', [...], t0)`, `Zoom(t_in, t_out, (cx, cy), escala, rampa)` com as funções de desenho, `post = make_post([...], BEN)`. Todos os tempos em segundos do vídeo **original** (in.mp4). Atenção: o centro do zoom precisa respeitar `cy <= 1080 - 540/escala`, senão aparece borda.
7. Prévia: `python3 /home/claude/aulas/run.py preview t1 t2 ...` → `/tmp/pv_<pasta>_<t>.jpg`. Ajustar sobreposição de etiquetas.
8. Render: `bash /home/claude/aulas/go.sh /home/claude/aulas/<nome> Aula_Asana_<Nome>_final.mp4` (2 partes em paralelo, mistura voz normalizada + digitação, aplica CUTS, CRF 23). ~10 min para 6 min de aula. Ficar no turno esperando (processos em segundo plano morrem quando a resposta acaba). Para enfileirar, esperar o `FIM` no go.log do anterior com `until grep -qs FIM <dir>/go.log; do sleep 10; done` (não usar `pgrep -f` com um texto que aparece no próprio comando — ele se acha e trava).
9. Conferir 3–6 quadros e a duração; mandar com SendUserFile.

Converter tempos que a Amanda passa: ela fala os minutos do vídeo **entregue** (já cortado). Tempo original = tempo dela + SS (+ duração dos CUTS anteriores, se houver).

Arquivos:
- `scripts/bp.py`: placa branca sobre o buraco (detecta a tomada, plano de cor ajustado, máscara antialias 8x, oclusão por pele vinda de fora)
- `scripts/typetext.py`: título digitando (Open Sans)
- `scripts/didatico.py`: Zoom (smoothstep), arrow, curved_arrow, dashed, label, books, composite, Bullets
- `scripts/aulas/process_base.py` + `assets_base.py`: limpeza do enquadramento da sala (TV, janela, tomada, buraco)
- `scripts/aulas/common.py`: atalhos `title`, `ben`, `fade`, `make_post`, `lab_arrow` (seta de `alvo+off` até o alvo com etiqueta na ponta)
- `scripts/aulas/run.py`: preview e render quadro a quadro (limpeza → zoom/esquemas → benefícios)
- `scripts/aulas/go.sh`: render em 2 partes + áudio + cortes
- `scripts/aulas/exemplos/cfg_*.py`: as configurações exatas das 5 aulas aprovadas (cobra, danc = dançarino, cpb = cachorro p/ baixo, cpc = cachorro p/ cima, golf = golfinho)

## Conteúdo que a Amanda já validou (reaproveitar)

- Nomes: Golfinho = **Catur Svanasana** (não Ardha Pincha Mayurasana). Gesto polegar+indicador = **Jnana Mudra**; tag: "Mudras são gestos com as mãos usados no yoga. A palavra em sânscrito não tem tradução exata."
- Cachorro olhando para cima: diferenciar da cobra (na cobra o quadril fica no chão; no cachorro p/ cima quadril e coxas saem do chão e o peso fica no dorso dos pés).
- Cachorro olhando para baixo: palmas e solas no chão, calcanhar pode não encostar, coluna alinhada; adaptações: joelhos levemente dobrados, pedalar, subir e descer calcanhares.
- Golfinho: antebraços ativos e paralelos (mão com mão, cotovelo com cotovelo), cabeça no ar entre os cotovelos, montar na ordem braços → joelhos → pés.
- Dançarino: começar com pouca inclinação; com equilíbrio, inclinar aos poucos; afastar panturrilha da coxa e levar o pé ao teto; desfazer com calma, sem despencar.
- Benefícios sempre incluem "fortalece mãos e articulações" quando a postura apoia peso nas mãos/pés.

## Preparação dos vídeos (Amanda)

1. Gravações em 4K são grandes demais (limite de 400 MB por arquivo).
2. HandBrake: Abrir Arquivo de Origem → Perfil **Fast 1080p30** → Salvar Como em **D:\QGY\fotos AY\final** (nunca no C:, que está sem espaço) → Adicionar à Fila → Iniciar.
3. Computador sem suspender e app do Claude aberto.
4. Downloads direto no HD (D:). Se falhar, pedir versão leve (CRF 26) ou gravação em partes com `.bat`.

## Histórico v1 (Árvore, Guerreiro 3, Vaca e Gato e anteriores)

v1 usava `scripts/process_enquadramento_sala.py` + `mux_title.sh`, título por 60 s, som de digitação com volume 0.8 sem normalizar a voz (ficou alto demais) e corte num segundo passo. Lições que continuam valendo:
- Ganho de luz "robusto" (só pixels parecidos com o fundo), senão a mão perto do buraco desliga a correção.
- A placa branca precisa de máscara antialias, senão aparece "degrau" na borda.
- A área protegida em volta da placa precisa ser maior que a placa, senão aparece uma manchinha rosa em cima dela.
- Vídeo com a câmera mexendo no fim: pular as correções quando a diferença da parede passa de 20.
