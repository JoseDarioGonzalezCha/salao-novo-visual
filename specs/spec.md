# Spec — Protótipo SAL-002 · Salão Novo Visual

Herda a `knowledge/constituicao-sdd.md` (seções 1, 2, 3 e 5) e as decisões da Viva Casa (SAL-007 v1.3.2), da In'Canto (BAR-001), da Petters (BAR-002) e do Luz do Sol (SAL-001). Aqui ficam só os dados deste lead, os requisitos e as exceções.

- **Versão:** 1.0 — 08/12/2026
- **Lead:** SAL-002 · prioridade A (75 pontos, Rodada de prospecção nº 1)
- **Arquivos publicados:** `public/index.html`, `public/css/style.css`, `public/js/main.js`
- **Fonte do código:** `src/index.template.html` + `src/build.py` (links) e `src/input.css` + `src/tailwind.config.js` (CSS)

---

## 1. Contexto (dados conferidos em 08/12/2026)

| Dado | Valor | Fonte |
|---|---|---|
| Nome | Salão Novo Visual | [Verificado: título da página de links novovisualbnu.keepo.bio]. No Facebook: "Novo Visual cabeleireiros". |
| Segmento | Salão de beleza (cabelo, unhas, maquiagem) | [Verificado: keepo.bio] |
| Endereço | R. Dr. Amadeu da Luz, 206 · Centro, Blumenau - SC, 89010-160 | [Verificado: keepo.bio (rua e número) + magicpin e salaodebeleza.org (CEP)] |
| WhatsApp | (47) 99151-1987 | [Verificado: link `api.whatsapp.com/send?phone=5547991511987` da página de links e Rodada 1] |
| Conta de WhatsApp | Não conferida | O Chrome do José não estava conectado nesta sessão. **Pendente (José).** Nada foi enviado. |
| Botão "QUERO AGENDAR" | Continua apontando para `https://wa.me/47991511987`, sem o 55 | [Verificado: configuração da página keepo, lida no navegador em 08/12/2026; página publicada em 26/03/2025]. O gancho da mensagem D0 continua válido. |
| Telefone fixo | (47) 3326-5453 | [Verificado: magicpin e salaodebeleza.org]. Fontes de diretório, sem confirmação recente → **não entra na página**. |
| Instagram | @novovisualbnu | [Verificado: link da página de links]. Existe também @novovisucab ("Novo Visual#Cabeleireiros"), não confirmado como do salão → não usado. |
| Facebook | facebook.com/novovisualbnu | [Verificado: link da página de links] |
| Frase | "Há 30 anos cuidando de você!" | [Verificado: keepo.bio] |
| Sobre | Relação com o cliente, acolhimento, confiança | [Verificado: keepo.bio] — reescrito com outras palavras |
| Serviços | Coloração, corte, alisamento, manicure, pedicure, maquiagem | [Verificado: keepo.bio] |
| Horários | Ter a Sex 9h–20h · Sáb 9h–16h | [Verificado: keepo.bio] |
| Segunda | "Sob consulta" | keepo não cita; salaodebeleza.org (perfil não reivindicado, antigo) diz Seg–Sex 9h–18h. Conflito → "Sob consulta". [Suposição] |
| Domingo | Fechado | keepo não cita; salaodebeleza.org diz fechado. [Suposição apoiada por 1 fonte] |
| Acessibilidade | Entrada, estacionamento e banheiro acessíveis para cadeira de rodas | [Verificado: magicpin, que reproduz atributos do Google]. Conferir no Google Maps. |
| Nota no Google | 4,9 com 122 avaliações (magicpin) · 4,8 na Rodada 1 | **Não entra na página** (regra da Viva Casa v1.3.2) |
| Google Maps | cid 12915752268777968186 (0xb33df8420374d23a) | [Verificado: link de mapa da página de links] |
| Preços, equipe, logo, fotos | — | [Não encontrado] / não usados |

**Oportunidade principal (Rodada 1):** o agendamento depende de uma página de links (keepo) com o botão "QUERO AGENDAR" que estava com o número sem o 55. O protótipo põe serviços, horários, endereço e um WhatsApp que funciona numa página só.

## 2. Objetivo

Mostrar ao Novo Visual como uma cliente que acha o salão pelo Google ou pelo Instagram veria os serviços, os horários e o endereço, e agendaria pelo WhatsApp em um clique.

## 3. Requisitos

| ID | Seção | Conteúdo e origem |
|---|---|---|
| RF-01 | Faixa de demonstração | Curta abaixo de 640 px, longa acima. Repetida no rodapé. [Genérico] |
| RF-02 | Hero | Segmento e bairro, nome, "Há 30 anos cuidando de você." [Verificado], linha com serviços e rua. Principal "Agendar pelo WhatsApp" + secundário "Ver serviços". Selo "30 anos". Sem nota do Google. |
| RF-03 | Serviços | 3 cartões (Cabelo, Unhas, Maquiagem) com os 6 serviços verificados; frase curta por cartão [Genérico], sem preço e sem promessa. Link de texto com mensagem própria. |
| RF-04 | Galeria | 5 imagens do Unsplash + 1 no hero, já usadas e conferidas em protótipos anteriores, com aviso de imagens ilustrativas. |
| RF-05 | Horários e localização | Tabela (ver contexto), endereço, mapa incorporado com camada de reserva e link pelo cid. |
| RF-06 | Rodapé | WhatsApp, Instagram, Facebook e endereço + aviso de protótipo. Links com 44 px. |
| RF-07 | Botão flutuante | `main.js` igual ao dos outros protótipos. |
| RF-08 | Sobre o salão | 30 anos no Centro, texto do "sobre" reescrito, 3 itens: agendamento pelo WhatsApp, terça a sábado, acessibilidade. |

**Mensagens do WhatsApp (número 5547991511987):**

| Botão | Mensagem |
|---|---|
| Hero, cabeçalho, rodapé e flutuante | "Olá! Vi o site e gostaria de agendar um horário." |
| Cabelo | "Olá! Vi o site e gostaria de agendar um serviço de cabelo." |
| Unhas | "Olá! Vi o site e gostaria de agendar manicure ou pedicure." |
| Maquiagem | "Olá! Vi o site e gostaria de agendar uma maquiagem." |

## 4. Direção visual

- **Posicionamento:** salão tradicional do Centro, com 30 anos de casa, para clientes fiéis e novas. Clássico e elegante, sem ser frio. Diferente da Viva Casa (creme/café), In'Canto (preto/dourado), Petters (azul-noite/cobre) e Luz do Sol (ameixa/sol).
- **Paleta (3 cores):** verde-petróleo `#13363D` · marfim `#FAF6F1` · rosé `#E9A99B` (destaque no escuro). Apoio: terracota `#9C3F2C` (destaque no claro), nude `#F1E4DA` (fundo alternado), petróleo claro `#1E4A52`, suave `#4F5F62`, névoa `#D5E3E4`, verde WhatsApp `#0F7A3F`.
- **Contraste (WCAG AA):** petróleo/marfim 12,0:1 · petróleo/nude 10,4:1 · rosé/petróleo 6,5:1 · terracota/marfim 6,2:1 · terracota/nude 5,3:1 · suave/marfim 6,2:1 · suave/nude 5,4:1 · névoa/petróleo 9,8:1 · branco/verde 5,4:1.
- **Tipografia:** Playfair Display (títulos, com o nome em itálico) e Manrope (texto), Google Fonts, com Georgia e fontes do sistema de reserva.
- **Assinatura visual:** foto do hero em arco, selo redondo "30 anos", traços finos como marcadores de lista.

## 5. Exceções à constituição

| Regra | Exceção | Motivo |
|---|---|---|
| 3.2 / CA-07 arquivo único com Tailwind via CDN | Tailwind 3 compilado; HTML, CSS e JS separados | Padrão do José desde a Viva Casa v1.3. |

## 6. Critérios de aceitação

Constituição: CA-01 faixa em todas as telas · CA-02 `noindex, nofollow` · CA-03 nenhum dado sem fonte · CA-04 nada copiado do negócio · CA-05 WhatsApp correto · CA-06 layout em 360 e 1280 px · CA-07 sem erros no console.
Deste protótipo: CA-08 os 6 serviços verificados, sem preço e sem promessa · CA-09 horários iguais à página do salão · CA-10 `alt`, contraste AA, foco visível · CA-11 sem rolagem horizontal.
Padrões UX: CA-12 sem rolagem horizontal nem sobreposição em 320, 360, 390, 430, 768, 1024, 1280, 1440 e 1920 px · CA-13 no máximo um botão principal por tela · CA-14 flutuante não cobre horários nem endereço em 320 e 390 px · CA-15 toque ≥ 44 px · CA-16 mensagem coerente com cada botão · CA-17 mapa e links conferidos com a página publicada.
