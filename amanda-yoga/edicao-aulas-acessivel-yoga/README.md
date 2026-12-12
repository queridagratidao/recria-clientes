# Edição das aulas novas do Acessível Yoga (provisório)

**Provisório:** vale só para as aulas já gravadas com o iPhone 16 Pro antes de a Amanda pintar a parede branca e fechar o buraco da parede rosa. Gravações novas, depois da reforma, não precisam deste processo.

## Prompt para usar numa conversa nova

Copie e cole na conversa, trocando os nomes dos vídeos e das posturas:

```
Edite estas aulas do Acessível Yoga usando o padrão salvo no GitHub:
repositório queridagratidao/recria-clientes, pasta amanda-yoga/edicao-aulas-acessivel-yoga
(leia o README.md e use os scripts de lá).

Vídeos (já convertidos no HandBrake, Fast 1080p30, na pasta D:\QGY\fotos AY\final):
- <nome do arquivo 1> → título: <nome em sânscrito> / <nome em português>
- <nome do arquivo 2> → título: <nome em sânscrito> / <nome em português>

Mesma edição de sempre: limpar a TV, suavizar a janela, espelho branco no buraco da parede rosa,
limpar a parede branca em volta da tomada sem deformar a tomada, título digitando aos 0:30
com o som de teclado, ficando 1 minuto. Cortar 1 a 2 s antes do "Namastê" e 1 s depois do tchau.
Devolva em Full HD, arquivo leve.
```

## O que a edição faz

| Item | Como fica |
| --- | --- |
| TV | Tela escura e limpa, sem reflexo e sem as marcas do plástico, inclusive a borda de cima |
| Janela | Os dois vidros da esquerda com menos brilho e embaçado (melhora, não some) |
| Buraco da parede rosa | Espelho branco liso no lugar, igual à tomada ao lado, com bordas retas; mão, braço ou perna passam **na frente** dele; texto do Canva fica por cima |
| Parede branca | Descascado em volta da tomada e pontinhos escuros removidos; a tomada continua inteira |
| Título | Duas linhas brancas centralizadas na parede rosa (Open Sans), digitando letra por letra em 3 s a partir de 0:30, ficam 60 s e somem em 0,5 s |
| Som | Teclado (`recursos-compartilhados/sons/som-digitacao-teclado.mp3`) tocando junto com a digitação |
| Corte | Começa 1 a 2 s antes do "Namastê" (início da fala) e termina 1 s depois do tchau final; o resto (ir e sair do tapete) sai |
| Saída | MP4 Full HD 1080p, áudio original + som de teclado, arquivo leve (~100 a 130 MB) |

## Preparação dos vídeos (Amanda)

1. Gravações em 4K são grandes demais para enviar (limite de 400 MB por arquivo vindo do computador).
2. No HandBrake: Abrir Arquivo de Origem → Perfil **Fast 1080p30** → Salvar Como em **D:\QGY\fotos AY\final** (nunca no disco C:, que está sem espaço) → Adicionar à Fila. Repita para cada vídeo e clique em Iniciar Conversão.
3. Deixe o computador sem suspender e o app do Claude aberto enquanto Claude pega os arquivos.
4. Para baixar os vídeos prontos, salve direto no HD (D:). Se um download falhar, peça a versão "leve" (CRF 26, ~60 MB) ou que Claude grave o vídeo direto no HD em pedaços com um arquivo `.bat` para juntar.

## Como Claude executa (técnico)

Enquadramento "sala" (o mesmo do Guerreiro 2, Guerreiro 3, Árvore e Vaca e Gato, câmera no tripé ao lado do sofá, 1920x1080). Conferir antes com `cv2.phaseCorrelate` contra uma imagem limpa de um vídeo já feito: deslocamento < 2 px = mesmo enquadramento, pode usar as coordenadas dos scripts sem mudar nada. Se a câmera mudou de lugar, refazer as coordenadas (TV, janela, tomada, buraco, espelho) olhando uma imagem com grade.

Para cada vídeo, numa pasta de trabalho:

```bash
S=/caminho/para/recria-clientes/amanda-yoga/edicao-aulas-acessivel-yoga/scripts
ln -sf "/caminho/do/video.mp4" in.mp4
mkdir -p pf && ffmpeg -nostdin -v error -i in.mp4 -vf fps=1/2 -q:v 2 pf/g_%03d.jpg
python3 -c "import cv2,numpy as np,glob; fs=sorted(glob.glob('pf/g_*.jpg')); cv2.imwrite('plate.png', np.median(np.stack([cv2.imread(f) for f in fs]),0).astype(np.uint8))"
python3 $S/assets_enquadramento_sala.py          # gera assets.pkl (máscaras da TV, janela, tomada, buraco)
echo '{"linhas": ["Vrksasana", "Árvore"], "inicio": 30}' > titulo.json   # opcional: "tamanho" (59; 52 para nomes longos), "duracao" (60)
# conferir 3 ou 4 quadros antes de processar o vídeo todo (fix(frame, t) do process)
N=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 in.mp4)   # vídeo a 29,97 fps
python3 $S/process_enquadramento_sala.py render 0 $(python3 -c "print($N/30)") c1.mp4
bash $S/mux_title.sh "$PWD" Aula_final.mp4 30    # junta c*.mp4, mistura o som de teclado em 0:30
```

Corte (depois do mux): achar o início e o fim da fala com
`ffmpeg -i in.mp4 -vn -af "highpass=f=120,lowpass=f=4000,silencedetect=n=-38dB:d=1.5" -f null -`
(primeiro `silence_end` = começo da fala; último `silence_start` = fim). Conferir com 2 ou 3 quadros, porque um barulho antes da fala pode enganar.
Cortar com `ffmpeg -ss (início - 1.5) -to (fim + 1.0) -i Aula_final.mp4 -c:v libx264 -preset veryfast -crf 23 -c:a aac -b:a 160k -movflags +faststart Aula_final_cortada.mp4`.
O título continua aos 0:30 do vídeo original (uns 20 s depois do começo da aula cortada).

Para vídeos longos, dividir em 2 partes em paralelo: parte 1 `render 0 (N/2)/30`, parte 2 `render (N/2)*1001/30000 (N/2)/30`, saídas `c1.mp4` e `c2.mp4`.

Arquivos em `scripts/`:
- `bp.py`: espelho branco (detecta a tomada, faz uma placa lisa com bordas antialias, coloca sobre o buraco; mão/perna ficam na frente; texto branco fica na frente)
- `typetext.py`: título digitando no estilo do Canva da Amanda (fonte em `fonts/OpenSans-Regular.ttf`)
- `assets_enquadramento_sala.py`: coordenadas do enquadramento da sala e máscaras de limpeza
- `process_enquadramento_sala.py`: aplica tudo quadro a quadro e gera o MP4 1080p
- `mux_title.sh`: junta as partes e mistura o áudio original com o som de teclado

Lições aprendidas:
- Usar o ganho de luz "robusto" (só pixels parecidos com o fundo), senão a mão perto do buraco desliga a correção.
- A placa branca precisa de máscara antialias, senão aparece um "degrau" na borda.
- A área protegida em volta da placa precisa ser maior que a placa, senão aparece uma manchinha rosa (a borda do buraco) em cima dela.
