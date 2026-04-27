---
sidebar_position: 4
title: Flujo del juego
---

# Flujo del juego

El juego esta dividido en tres ciclos: dibujo, actualizacion por frame y actualizacion por temporizador.

## 1. Dibujo en pantalla

La funcion `draw()` limpia la pantalla, pinta el fondo y decide que mostrar:

| Condicion | Resultado |
| --- | --- |
| `game_over` | Muestra `GAME OVER!`. |
| `game_complete` | Muestra `YOU WON!`. |
| Juego activo | Dibuja al heroe, las guaridas y los contadores. |

`draw_lairs()` recorre la lista `lairs` y dibuja cada dragon. Los huevos solo se dibujan cuando `egg_hidden` es `False`.

`draw_counters()` pinta los iconos y numeros de huevos recolectados y vidas restantes.

## 2. Movimiento del jugador

La funcion `update()` se ejecuta continuamente. Lee el teclado, mueve al heroe y limita su posicion dentro de la ventana.

```python
if keyboard.right:
    hero.x += MOVE_DISTANCE
elif keyboard.left:
    hero.x -= MOVE_DISTANCE
elif keyboard.down:
    hero.y += MOVE_DISTANCE
elif keyboard.up:
    hero.y -= MOVE_DISTANCE
```

Al final de cada actualizacion se llama `check_for_collisions()` para detectar huevos y ataques de dragones.

## 3. Temporizador de guaridas

La funcion `update_lairs()` se agenda con:

```python
clock.schedule_interval(update_lairs, 1)
```

Cada segundo actualiza:

| Funcion | Responsabilidad |
| --- | --- |
| `update_sleeping_dragon(lair)` | Incrementa el contador de sueno o despierta al dragon. |
| `update_waking_dragon(lair)` | Incrementa el contador despierto o vuelve a dormir al dragon. |
| `update_egg(lair)` | Hace reaparecer huevos ocultos despues de `EGG_HIDE_TIME`. |

## 4. Colisiones

La deteccion tiene dos caminos:

| Colision | Funcion | Resultado |
| --- | --- | --- |
| Heroe con huevos | `check_for_egg_collision(lair)` | Oculta huevos y suma `egg_count`. |
| Heroe cerca de dragon despierto | `check_for_dragon_collision(lair)` | Llama `handle_dragon_collision()`. |

La distancia al dragon se calcula con `math.hypot(x_distance, y_distance)`. Si es menor que `ATTACK_DISTANCE`, el heroe vuelve a `HERO_START` con una animacion y luego se descuenta una vida.

## 5. Final del juego

| Evento | Cambio de estado |
| --- | --- |
| `eggs_collected >= EGG_TARGET` | `game_complete = True` |
| `lives == 0` | `game_over = True` |
