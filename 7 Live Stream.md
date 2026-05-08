# YouTube Lo-Fi 24/7 Live Stream

Este projeto permite criar uma live infinita no YouTube tocando músicas Lo-Fi automaticamente usando Python e FFmpeg.

## Como funciona

O script `main.py` seleciona aleatoriamente uma música de uma lista de fontes (URLs de MP3) e usa o FFmpeg para combinar essa música com uma imagem de fundo estática, enviando o stream para o YouTube via protocolo RTMP.

## Configuração no Render.com

Para hospedar este projeto no Render:

1.  **Crie um novo Background Worker** no painel do Render.
2.  **Conecte seu repositório GitHub** contendo estes arquivos.
3.  **Configurações de Ambiente (Environment Variables):**
    *   `YOUTUBE_STREAM_KEY`: Sua chave de transmissão do YouTube (encontrada no YouTube Studio).
    *   `BACKGROUND_IMAGE_URL`: (Opcional) URL de uma imagem para o fundo da live.
4.  **Plano:** Escolha um plano que suporte processos de longa duração. *Nota: O plano gratuito do Render tem limites de banda que podem ser atingidos rapidamente por uma live de vídeo.*

## Desenvolvimento Local

Se quiser testar localmente:

1.  Instale o FFmpeg no seu sistema.
2.  Instale as dependências: `pip install -r requirements.txt`.
3.  Defina a variável de ambiente: `export YOUTUBE_STREAM_KEY=sua_chave_aqui`.
4.  Execute: `python main.py`.

## Fontes de Música

Atualmente, o script usa uma lista estática no `main.py`. Você pode expandir a função `get_random_music()` para buscar músicas de uma API real ou de um banco de dados.
