// O botão flutuante de WhatsApp só aparece quando nenhum outro botão de WhatsApp
// está na tela: some enquanto o botão principal do topo ou o rodapé estão visíveis.
(function () {
  var flutuante = document.getElementById('zap-flutuante');
  var alvos = [document.getElementById('cta-hero'), document.getElementById('contato')].filter(Boolean);
  if (!flutuante || !alvos.length || !('IntersectionObserver' in window)) return;
  var visiveis = new Set();
  var observador = new IntersectionObserver(function (entradas) {
    entradas.forEach(function (e) {
      if (e.isIntersecting) visiveis.add(e.target); else visiveis.delete(e.target);
    });
    flutuante.classList.toggle('oculto', visiveis.size > 0);
  });
  alvos.forEach(function (alvo) { observador.observe(alvo); });
})();
