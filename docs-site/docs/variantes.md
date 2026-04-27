---
sidebar_position: 5
title: Cambios y variantes
---

# Cambios y variantes

El repositorio contiene tres archivos que muestran la evolucion del juego.

## Comparacion rapida

| Archivo | Estado | Diferencias principales |
| --- | --- | --- |
| `dragons(parte1).py` | Base inicial | Define constantes, guaridas y `draw()`, pero `draw_lairs()` y `draw_counters()` siguen con `pass`. |
| `dragons(Juego completo).py` | Juego completo | Incluye dibujo, movimiento, temporizadores, colisiones, victoria y derrota. |
| `dragons(hacks and tweaks) - Copy.py` | Version experimental | Ajusta dificultad, cambia el sprite del heroe e introduce despertar aleatorio. |

## Version completa

La version completa usa ciclos de sueno deterministas:

| Guarida | Huevos | `sleep_length` |
| --- | ---: | ---: |
| Facil | `1` | `10` |
| Media | `2` | `7` |
| Dificil | `3` | `4` |

Tambien usa:

| Configuracion | Valor |
| --- | --- |
| Heroe | `Actor("hero", pos=HERO_START)` |
| Distancia de ataque | `200` |
| Despertar | El dragon despierta cuando `sleep_counter >= sleep_length`. |

## Hacks and tweaks

La version experimental modifica la experiencia:

| Cambio | Efecto |
| --- | --- |
| `import random` | Permite decisiones aleatorias. |
| `ATTACK_DISTANCE = 230` | El radio de peligro del dragon es mayor. |
| `sleep_length = 0` en las tres guaridas | El dragon puede intentar despertar desde el primer ciclo. |
| `random.choice([True, False])` | El despertar no siempre ocurre, incluso cuando el contador ya cumple la condicion. |
| `Actor("niña", pos=HERO_START)` | Cambia el sprite del personaje. |
| Bloque comentado de `hero2` | Deja una base para experimentar con segundo jugador. |

## Recomendacion para presentar

Para una demostracion estable usa `dragons(Juego completo).py`. Para mostrar modificaciones de dificultad o ideas futuras usa `dragons(hacks and tweaks) - Copy.py`.
