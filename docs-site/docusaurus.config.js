// @ts-check

/** @type {import('@docusaurus/types').Config} */
const config = {
  title: 'Sleeping Dragons',
  tagline: 'Documentacion clara del juego hecho con Pygame Zero',
  url: 'http://localhost:3000',
  baseUrl: '/',
  organizationName: 'sleeping-dragons',
  projectName: 'sleeping-dragons-docs',
  onBrokenLinks: 'throw',
  markdown: {
    hooks: {
      onBrokenMarkdownLinks: 'warn',
    },
  },
  i18n: {
    defaultLocale: 'es',
    locales: ['es'],
  },
  presets: [
    [
      'classic',
      {
        docs: {
          sidebarPath: require.resolve('./sidebars.js'),
          routeBasePath: 'docs',
          editUrl: undefined,
        },
        blog: false,
        theme: {
          customCss: require.resolve('./src/css/custom.css'),
        },
      },
    ],
  ],
  themeConfig:
    /** @type {import('@docusaurus/preset-classic').ThemeConfig} */
    ({
      colorMode: {
        defaultMode: 'light',
        respectPrefersColorScheme: true,
      },
      navbar: {
        title: 'Sleeping Dragons',
        items: [
          {
            type: 'docSidebar',
            sidebarId: 'tutorialSidebar',
            position: 'left',
            label: 'Documentacion',
          },
          {
            to: '/docs/variantes',
            label: 'Variantes',
            position: 'left',
          },
        ],
      },
      footer: {
        style: 'dark',
        links: [
          {
            title: 'Proyecto',
            items: [
              {
                label: 'Resumen',
                to: '/docs/intro',
              },
              {
                label: 'Flujo del juego',
                to: '/docs/flujo-del-juego',
              },
            ],
          },
        ],
        copyright: `Sleeping Dragons ${new Date().getFullYear()}`,
      },
      prism: {
        theme: require('prism-react-renderer').themes.github,
        darkTheme: require('prism-react-renderer').themes.dracula,
      },
    }),
};

module.exports = config;
