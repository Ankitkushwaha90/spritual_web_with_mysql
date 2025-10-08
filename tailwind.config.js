/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./spirituality/templates/**/*.html",
    "./spirituality/static/src/**/*.js",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          DEFAULT: '#4d0000',
          dark: '#330000',
          light: '#800000',
        },
        accent: '#d4af37',
      },
      fontFamily: {
        'playfair': ['Playfair Display', 'serif'],
        'poppins': ['Poppins', 'sans-serif'],
      },
    },
  },
  plugins: [],
}
