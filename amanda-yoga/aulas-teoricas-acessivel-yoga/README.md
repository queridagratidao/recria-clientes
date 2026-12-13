# Aulas teóricas do Acessível Yoga — vídeo animado + PDF de apoio

Padrão aprovado pela Amanda em dez/2026 (Aula 1 e 2).

## Fluxo por aula
1. Claude escreve o **roteiro em blocos** (a partir do PDF antigo e da transcrição do YouTube). Amanda grava com microfone de lapela, com 2 s de pausa entre blocos, e manda o .m4a + os tempos dos trechos errados para cortar.
2. Áudio: aplicar cortes (encaixar nas pausas com `silencedetect d=0.3`), cortar o ruído inicial, `highpass=f=80,afftdn=nf=-30,loudnorm=I=-16:TP=-1.5:LRA=11`.
3. Encontrar o início de cada bloco: `silencedetect=n=-30dB:d=1.2` no áudio já cortado; pausas ≥ ~3 s costumam ser troca de bloco; conferir com a contagem de palavras do roteiro (~120–150 palavras/min). Escrever `aulas/aN/bs.js` com `window.BS=[inícios]` e `window.END=duração`.
4. Vídeo: `aulas/aN/video.html` (cenas com `data-sb`/`data-eb` = blocos; elementos com `data-b`, `data-o` = fração do bloco, `data-frac`). Prévia: `python3 filmar.py <video.html> --stills t1 t2`. Render: 2 metades em paralelo com `filmar.py <html> out.mp4 t0 t1`, concat + `-tune stillimage -crf 24` + voz.
5. PDF: `aulas/aN/conteudo.py` → `python3 gen_pdf.py <pasta>` (capa, página "Sua professora", páginas de conteúdo, rodapé com aviso de uso pessoal e @queridagratidaoyoga).

## Identidade
Cores do site Acessível Yoga: verde #4A6741 / #7A9E72 / #EEF3EC, dourado #C8A96E / #A8833A / #F5E6CC, creme #FAF8F4. Fontes Playfair Display + Lato (@fontsource, woff2 em `fonts/` via `npm pack`).

## Preferências da Amanda
- Nada de "livrinho"/diminutivos: "este material".
- Página da professora: foto meditando no tapete (foto_autora.jpg), sem caixinhas de números; frase de propósito dela.
- Logo ainda não definido (ela vai gerar fora; depois aplicar nos PDFs e aberturas).
- Linhas praticadas no curso: Hatha Yoga e Vinyasa Yoga. Golfinho = Catur Svanasana. Benefícios de saúde sempre como apoio, não substituto de tratamento.
