---
sidebar_position: 2
title: Ejecucion
---

# Ejecucion local

El juego usa Pygame Zero, por lo que se ejecuta con `pgzrun`.

## Requisitos

| Herramienta | Uso |
| --- | --- |
| Python 3 | Lenguaje del juego. |
| Pygame Zero | Motor sencillo para sprites, teclado, dibujo y temporizadores. |
| Assets PNG | Imagenes cargadas por `Actor(...)` y `screen.blit(...)`. |

## Instalar dependencia de Python

```bash
pip install pgzero
```

## Ejecutar la version completa

```bash
pgzrun "dragons(Juego completo).py"
```

## Ejecutar la version experimental

```bash
pgzrun "dragons(hacks and tweaks) - Copy.py"
```

## Ejecutar esta documentacion

Desde el directorio `docs-site`:

```bash
npm install
npm run start
```

El sitio queda disponible en `http://localhost:3000`. Si ese puerto ya esta ocupado, Docusaurus puede usar otro puerto, como `http://localhost:3001`.

## Nota sobre imagenes

Pygame Zero normalmente busca las imagenes dentro de una carpeta llamada `images`. Si algun asset no carga, confirma que los archivos PNG esten disponibles ahi y que el nombre coincida con el texto usado en `Actor("nombre")` o `screen.blit("nombre", ...)`.
