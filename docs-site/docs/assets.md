---
sidebar_position: 6
title: Assets
---

# Assets del juego

Estos son los assets visibles en el repositorio y los nombres que el codigo espera cargar.

## Sprites disponibles

| Archivo | Vista | Uso esperado |
| --- | --- | --- |
| `one-egg.png` | ![Un huevo](/img/one-egg.png) | Guarida facil. |
| `two-eggs.png` | ![Dos huevos](/img/two-eggs.png) | Guarida media. |
| `three-eggs.png` | ![Tres huevos](/img/three-eggs.png) | Guarida dificil. |
| `vikingo.png` | ![Vikingo](/img/vikingo.png) | Sprite disponible para personaje o material visual. |

## Nombres referenciados por el codigo

| Nombre | Donde aparece |
| --- | --- |
| `dragon-asleep` | `Actor("dragon-asleep", ...)` |
| `dragon-awake` | Cambio de imagen del dragon despierto. |
| `one-egg` | Huevos de la guarida facil. |
| `two-eggs` | Huevos de la guarida media. |
| `three-eggs` | Huevos de la guarida dificil. |
| `dungeon` | Fondo del escenario con `screen.blit("dungeon", ...)`. |
| `egg-count` | Icono del contador de huevos. |
| `life-count` | Icono del contador de vidas. |
| `hero` | Sprite del heroe en la version completa. |
| `niña` | Sprite del heroe en la version experimental. |

## Checklist antes de ejecutar

- Confirmar que cada asset PNG exista.
- Colocar las imagenes en la carpeta que Pygame Zero este usando para cargar sprites.
- Mantener el nombre del archivo igual al nombre usado en el codigo, sin la extension `.png`.
- Revisar que los assets con caracteres especiales, como `niña`, funcionen correctamente en el sistema operativo usado para la presentacion.
