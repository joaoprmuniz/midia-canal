# Padrão de edição v3 (corte NASA, teste técnico)

Scripts usados para gerar o corte vertical 1080x1920 aprovado como padrão v3.
Requisitos: Python 3 com numpy, Pillow e scipy; ffmpeg. Fonte: vídeo NASA (domínio público), não versionado aqui.

- `track.py`: rastreia (cor amarela do traje) a posição do astronauta no vídeo-fonte a 10 fps e grava `track.json`. Entrada: caminho `S` e intervalo `T0,T1` no topo do arquivo.
- `build.py`: recorta o trecho (`T0`,`T1`), faz o enquadramento 9:16 seguindo o astronauta (suavizado) e grava `video_raw.mp4` e `meta.json`. Entrada: caminho `S` no topo.
- `subs.py`: gera `legendas.ass` (versão v2 das legendas, mantida para histórico).
- `subs_v3.py`: gera `legendas_v3.ass` (legendas v3: palavras-chave em amarelo #FFC83D, crédito "Vídeo: NASA" discreto). Entrada: lista `C` de (texto, início, fim) com tempos do vídeo-fonte.

Como rodar (dentro de uma pasta de trabalho com o vídeo-fonte): `python3 track.py; python3 build.py; python3 subs_v3.py`. A queima das legendas e a mixagem final com ffmpeg não estão nestes scripts [HIPÓTESE: foram feitas por comando ffmpeg manual com `legendas_v3.ass`]. Os caminhos `S` apontam para o ambiente da sessão e precisam ser ajustados.
