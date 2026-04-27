---
sidebar_position: 1
title: Resumen
---

# Sleeping Dragons

Sleeping Dragons es un videojuego creado con Pygame Zero. El jugador controla un heroe que entra a tres guaridas para recolectar huevos sin acercarse demasiado a los dragones cuando estan despiertos.

## Objetivo

Recolectar `20` huevos antes de perder las `3` vidas disponibles.

## Controles

| Tecla | Accion |
| --- | --- |
| Flecha derecha | Mover al heroe hacia la derecha |
| Flecha izquierda | Mover al heroe hacia la izquierda |
| Flecha arriba | Mover al heroe hacia arriba |
| Flecha abajo | Mover al heroe hacia abajo |

## Reglas principales

| Regla | Detalle |
| --- | --- |
| Huevos | Cada guarida tiene una cantidad distinta: `1`, `2` o `3` huevos. |
| Dragones | Los dragones alternan entre `dragon-asleep` y `dragon-awake`. |
| Ataque | Si el heroe esta dentro de la distancia de ataque mientras el dragon esta despierto, pierde una vida. |
| Victoria | Al llegar a `EGG_TARGET`, el juego muestra `YOU WON!`. |
| Derrota | Al llegar a `0` vidas, el juego muestra `GAME OVER!`. |

## Archivos principales

| Archivo | Uso |
| --- | --- |
| `dragons(parte1).py` | Version inicial con estructura de dibujo y funciones pendientes. |
| `dragons(Juego completo).py` | Version completa y determinista del juego. |
| `dragons(hacks and tweaks) - Copy.py` | Version experimental con ajustes de dificultad y comportamiento aleatorio. |
