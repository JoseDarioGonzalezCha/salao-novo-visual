# Verificação — Protótipo SAL-002 · Salão Novo Visual

- **Data:** 08/12/2026 · **Spec:** v1.0
- **Como foi testado:** Chrome headless (Playwright) com os arquivos reais, em 320×568, 360×740, 390×844, 430×932, 768×1024, 1024×768, 1280×800, 1440×900 e 1920×1080, com varredura de rolagem. Fotos, fontes e mapa ficam bloqueados nesse ambiente (erros dessas requisições foram filtrados). Resultado bruto em `resultado-testes.json`.

| Critério | Resultado | Evidência |
|---|---|---|
| CA-01 Faixa em todas as telas | ✅ | Fixa no topo, 34–35 px nas 9 larguras; aviso repetido no rodapé. |
| CA-02 `noindex, nofollow` | ✅ | Meta presente. |
| CA-03 Nada sem fonte | ✅ | Números na página: horários e "30 anos" (página do salão), R. Dr. Amadeu da Luz 206, CEP 89010-160, (47) 99151-1987. Sem "R$", sem nota, sem equipe. Segunda "Sob consulta" e domingo "Fechado" marcados como suposição na spec. |
| CA-04 Nada copiado | ✅ | 6 imagens do Unsplash; nome em texto, sem logo; texto "sobre" reescrito. |
| CA-05 WhatsApp correto | ✅ parcial | 7 links para `wa.me/5547991511987`, o mesmo número do link de WhatsApp do salão. Conta confirmada pelo José (ver Publicação). |
| CA-06 360 e 1280 px | ✅ | Sem rolagem lateral nem sobreposição; tela de 390 px conferida em imagem. |
| CA-07 Console | ✅ | 0 erros e 0 avisos do próprio site nas 9 larguras. |
| CA-08 6 serviços, sem preço/promessa | ✅ | Busca por "garant", "100%", "definitiv", "resultado", "R$": nada. |
| CA-09 Horários | ✅ | Ter a Sex 9h às 20h, Sáb 9h às 16h (página do salão). |
| CA-10 `alt`, contraste, foco | ✅ | `alt` reaproveitado de imagens já conferidas nos protótipos SAL-007 e SAL-001; contrastes de 5,3:1 a 12,0:1; foco de 3 px; "Pular para o conteúdo". |
| CA-11 / CA-12 Sem rolagem horizontal | ✅ | `scrollWidth` igual à janela nas 9 larguras. |
| CA-13 Um principal por tela | ✅ | Máximo de 1 botão verde visível em toda a rolagem. |
| CA-14 Flutuante × horários e endereço | ✅ | Nada sob o botão em 320, 360 e 390 px (após o ajuste P2 "Sob consulta"). |
| CA-15 Toque ≥ 44 px | ✅ | Nenhum link ou botão visível abaixo de 44 px. |
| CA-16 Mensagem por botão | ✅ | 4 mensagens, conforme a spec. |
| CA-17 Mapa e links | ✅ | Conferido na página publicada (ver Publicação). |

**Não testado:** fotos, fontes e mapa carregados (bloqueados no ambiente de teste), leitor de tela, celular físico, conta de WhatsApp.

**Conferido em 08/12/2026:** o botão "QUERO AGENDAR" da página do salão ainda aponta para `wa.me/47991511987` (sem o 55).

---

# Publicação — 08/12/2026

- **Endereço:** https://salao-novo-visual.onrender.com (Render, site estático, pasta `public`, deploy automático a cada push na `main`). Aprovado pelo José em 08/12/2026, ao mandar o repositório.
- **Repositório:** github.com/JoseDarioGonzalezCha/salao-novo-visual (privado).
- **CA-17 Mapa e links com a página publicada:** ✅ Conferido no navegador do Claude: as 6 fotos do Unsplash carregam; Playfair Display e Manrope carregam; o mapa mostra o pino "Salão Novo Visual" na R. Dr. Amadeu da Luz, 206; `noindex, nofollow` presente; 7 links de WhatsApp; sem rolagem horizontal no notebook.
- **Conta de WhatsApp:** ✅ confirmada pelo José em 08/12/2026. O WhatsApp mostra a conta como +55 47 9151-1987 (formato antigo, sem o 9 extra), que é o padrão das contas criadas antes do nono dígito. O link `wa.me/5547991511987` chega a essa conta. Nada foi enviado.
