# SAL-002 · Salão Novo Visual — protótipo

Protótipo de demonstração (não é o site oficial), feito por José González. Página marcada com `noindex`.

## Pastas
- `public/` — o site: `index.html`, `css/style.css`, `js/main.js`. Abra o `index.html` com dois cliques.
- `specs/` — `spec.md`, `auditoria-ux.md`, `verificacao.md` e `resultado-testes.json`.
- `src/` — fonte para gerar o site: `index.template.html` + `build.py` (links de WhatsApp, fotos e mapa) e `input.css` + `tailwind.config.js` (CSS).

## Alterar
1. Atualize a `specs/spec.md` (versão, data e motivo).
2. Edite `src/index.template.html` ou `src/input.css`.
3. Na pasta `SAL-002`: `python3 src/build.py` e `npx tailwindcss@3 -c src/tailwind.config.js -i src/input.css -o public/css/style.css --minify`.
4. Suba o número `?v=` dos links de CSS e JS no template, para furar o cache.

## Publicar (Render, depois da aprovação do José)
Static Site ligado a este repositório · Build command: vazio · Publish directory: `public` · deploy automático na `main`.
