---
sidebar_position: 3
title: Estructura del proyecto
---

# Estructura del proyecto

El repositorio esta organizado como un proyecto pequeño de Pygame Zero con tres variantes del mismo juego.

| Recurso | Descripcion |
| --- | --- |
| `README.md` | Presentacion corta del proyecto. |
| `dragons(parte1).py` | Primer avance del juego. |
| `dragons(Juego completo).py` | Implementacion completa. |
| `dragons(hacks and tweaks) - Copy.py` | Version modificada para experimentar con dificultad. |
| `one-egg.png`, `two-eggs.png`, `three-eggs.png` | Sprites de huevos usados por las guaridas. |
| `vikingo.png` | Sprite disponible en el repositorio para personaje o presentacion visual. |
| `docs-site/` | Sitio Docusaurus para documentar el proyecto. |

## Constantes importantes

| Constante | Valor base | Funcion |
| --- | ---: | --- |
| `WIDTH` | `800` | Ancho de la ventana. |
| `HEIGHT` | `600` | Alto de la ventana. |
| `EGG_TARGET` | `20` | Huevos necesarios para ganar. |
| `HERO_START` | `(200, 300)` | Posicion inicial del heroe. |
| `ATTACK_DISTANCE` | `200` o `230` | Distancia de ataque del dragon, segun version. |
| `DRAGON_WAKE_TIME` | `2` | Segundos que el dragon permanece despierto. |
| `EGG_HIDE_TIME` | `2` | Segundos que los huevos permanecen ocultos tras ser recolectados. |
| `MOVE_DISTANCE` | `5` | Pixeles que avanza el heroe por actualizacion. |

## Estado global

| Variable | Funcion |
| --- | --- |
| `lives` | Vidas restantes del jugador. |
| `eggs_collected` | Total de huevos recolectados. |
| `game_over` | Indica derrota. |
| `game_complete` | Indica victoria. |
| `reset_required` | Evita descontar varias vidas mientras el heroe vuelve al inicio. |

## Modelo de guarida

Cada guarida se representa como un diccionario con el dragon, los huevos y los contadores de estado:

```python
{
    "dragon": Actor("dragon-asleep", pos=(600, 100)),
    "eggs": Actor("one-egg", pos=(400, 100)),
    "egg_count": 1,
    "egg_hidden": False,
    "egg_hide_counter": 0,
    "sleep_length": 10,
    "sleep_counter": 0,
    "wake_counter": 0,
}
```
