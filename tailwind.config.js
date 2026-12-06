// tailwind.config.js
module.exports = {
  content: [
    "./index.html",
    "./src/**/*.{js,jsx,ts,tsx}",
  ],
  darkMode: "class", // enable dark mode via class
  theme: {
    extend: {
      colors: {
        primary: "#1f2937", // dark slate
        accent: "#f59e0b", // amber
      },
    },
  },
  plugins: [],
};
