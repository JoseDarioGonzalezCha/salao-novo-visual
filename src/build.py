# Gera public/index.html a partir de index.template.html (links de WhatsApp, fotos e mapa).
# Uso (na pasta SAL-002): python3 src/build.py
import pathlib, urllib.parse
raiz = pathlib.Path(__file__).resolve().parent.parent
NUM = '5547991511987'  # (47) 99151-1987 — link de WhatsApp da página de links do salão (keepo.bio) e Rodada 1
def wa(msg): return f'https://wa.me/{NUM}?text=' + urllib.parse.quote(msg, safe='!')
def img(i): return f'https://images.unsplash.com/photo-{i}?auto=format&amp;fit=crop&amp;q=70'
v = {
  'WA_GERAL': wa('Olá! Vi o site e gostaria de agendar um horário.'),
  'WA_CABELO': wa('Olá! Vi o site e gostaria de agendar um serviço de cabelo.'),
  'WA_UNHAS': wa('Olá! Vi o site e gostaria de agendar manicure ou pedicure.'),
  'WA_MAQUIAGEM': wa('Olá! Vi o site e gostaria de agendar uma maquiagem.'),
  'IMG_HERO': img('1785456283212-338f5bc44d50'),
  'ALT_HERO': 'Duas mulheres de costas com cabelos longos e ondulados, um loiro e outro castanho com mechas (imagem ilustrativa)',
  'IMG_G1': img('1781450090585-1a511b7066d9'),
  'IMG_G2': img('1595475884562-073c30d45670'),
  'IMG_G3': img('1659391542239-9648f307c0b1'),
  'IMG_G4': img('1610992015762-45dca7fa3a85'),
  'IMG_G5': img('1550005869-5fca7db35ddb'),
  'ALT_G1': 'Interior de salão de beleza com cadeiras, espelhos e luz suave, em preto e branco (imagem ilustrativa)',
  'ALT_G2': 'Mãos erguendo escova de cabelo, tesoura e pincel de coloração contra um fundo branco (imagem ilustrativa)',
  'ALT_G3': 'Manicure pintando as unhas de uma cliente com esmalte verde (imagem ilustrativa)',
  'ALT_G4': 'Mãos com unhas esmaltadas em rosa claro sobre um tecido branco (imagem ilustrativa)',
  'ALT_G5': 'Maquiadora aplicando rímel nos cílios de uma cliente (imagem ilustrativa)',
  'MAPS_LINK': 'https://maps.google.com/?cid=12915752268777968186',
  'MAPS_EMBED': 'https://www.google.com/maps?q=' + urllib.parse.quote("Novo Visual, R. Dr. Amadeu da Luz, 206 - Centro, Blumenau - SC, 89010-160", safe='') + '&amp;output=embed',
}
html = (raiz / 'src/index.template.html').read_text(encoding='utf-8')
for k, val in v.items(): html = html.replace('{{' + k + '}}', val)
assert '{{' not in html, 'placeholder sem valor'
(raiz / 'public/index.html').write_text(html, encoding='utf-8')
print('ok', len(html.encode()))
