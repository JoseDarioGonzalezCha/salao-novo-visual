// Tailwind 3 — gera public/css/style.css a partir de input.css.
// Comando (na pasta SAL-002): npx tailwindcss@3 -c src/tailwind.config.js -i src/input.css -o public/css/style.css --minify
module.exports = {
  content: ['./public/index.html'],
  theme: {
    extend: {
      colors: {
        petroleo: '#13363D',      // texto principal e fundos escuros
        petroleoClaro: '#1E4A52', // cartões e fundos de imagem no escuro
        marfim: '#FAF6F1',        // fundo claro
        nude: '#F1E4DA',          // fundo alternado
        rose: '#E9A99B',          // destaques sobre o escuro
        terracota: '#9C3F2C',     // destaques sobre o claro
        suave: '#4F5F62',         // texto secundário no claro
        nevoa: '#D5E3E4',         // texto secundário no escuro
        zap: '#0F7A3F',
        zapEscuro: '#0B5E30',
      },
      fontFamily: {
        display: ['"Playfair Display"', 'Georgia', 'serif'],
        sans: ['Manrope', 'system-ui', '-apple-system', 'Segoe UI', 'Roboto', 'sans-serif'],
      },
    },
  },
  plugins: [],
};
