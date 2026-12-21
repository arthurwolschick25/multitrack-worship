# Trilha: como publicar no GitHub Pages

1. Crie uma conta em github.com e um repositório **público** (ex.: `trilha`).
2. Em "Add file → Upload files", envie o conteúdo desta pasta (index.html, manifest.json, sw.js, os ícones, songs.json, gerar_catalogo.py).
3. Em **Settings → Pages**: Source = "Deploy from a branch", Branch = `main` / `(root)` → Save. Em 1 a 2 minutos o app fica em `https://SEU-USUARIO.github.io/trilha/`.
4. No celular (Chrome): abra o link uma vez **com internet**, depois menu ⋮ → **Instalar app**.

## Adicionando músicas
1. No app, monte a música (mapa, seções etc.) e toque em **Exportar** (aba Ajustes).
2. No repositório, crie `songs/nome-da-musica/` e coloque lá os stems (mp3) e o arquivo `.trilha.json`.
3. Rode `python gerar_catalogo.py` (gera o `songs.json`) ou edite o `songs.json` na mão, e envie os arquivos.
4. No app: **Biblioteca → Atualizar → Baixar**. Depois de baixada, a música funciona offline.

Formato de uma entrada do `songs.json`:
`{"id":"tudo-e-teu","name":"Tudo é Teu","key":"C","bpm":78,"meta":"songs/tudo-e-teu/tudo.trilha.json","tracks":["songs/tudo-e-teu/baixo.mp3","songs/tudo-e-teu/bateria.mp3"]}`

O nome de cada faixa é o nome do arquivo sem extensão; precisa ser igual ao do `.trilha.json`.

## Trocar de host
A URL do catálogo fica na aba Biblioteca. Para mudar para outro servidor (ex.: Cloudflare R2), suba a pasta `songs/` e o `songs.json` lá e cole a nova URL do `songs.json`.
