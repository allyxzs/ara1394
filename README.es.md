<p align="center"><img src="assets/demo.gif" alt="Demo de ARA 1394" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo de ARA 1394" width="120"></p>

# ARA 1394 — Atelier de Futuros Posibles

**Proyectos inspirados en futuros posibles, ordenados en una mesa de prototipos coral amanecer — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1394/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1394 convierte proyectos inspirados en futuros posibles en una mesa de prototipos priorizada. Cada proyecto trae un escenario, un tipo, materiales, esfuerzo en horas, impacto (0–10) y viabilidad (0–10). El atelier calcula una puntuación heurística (0–100: el impacto pesa 60, la viabilidad 40, el esfuerzo penaliza hasta 20 puntos), una banda de prioridad, una fase sugerida (idea / prototipo / prueba), un plan de banco en pasos y agrega los materiales de toda la mesa.

- Mesa de prototipos con columnas idea / prototipo / prueba y fichas de proyecto
- Haz clic en una ficha para ver su plan de banco; materiales agregados con conteo
- Gráfico de puntuaciones generado por el propio código (`grafico`)
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión (fecha de referencia 2026-12-17)

## Interfaz

![ARA 1394](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1394 demo                 # añade --lang pt o --lang es
./bin/ara1394 atelier exemplo/projetos.json
./bin/ara1394 grafico assets/grafico.svg
./bin/ara1394 serve                # http://127.0.0.1:13940
make check
```

## Demo determinista

```text
ARA 1394 — Atelier de Futuros Posibles (demo, 2026-12-17)
- Shade Sail for Bus Stops     score  83.0  alta    prueba        12 h  hotter summers in the city
- Night Sky Postcards          score  70.5  alta    prueba         6 h  cities rediscovering dark skies
- Rainwater Reading Bench      score  70.0  alta    prototipo     24 h  water scarcity with sudden storms
- Grandparent Story Booth      score  69.0  media   prototipo     36 h  aging neighborhoods, living memory
- Micro Forest Kit             score  56.0  media   idea          80 h  streets that cool themselves
- Solar Kite Signal            score  39.0  baja    idea          60 h  off-grid festivals and blackouts
6 proyectos · 218.0 h en total · puntuación media 64.6 · 4 listos p/ prototipar
materiales: bamboo x2, reclaimed wood x2, rope x2, LEDs x1, card stock x1, fabric x1, filter mesh x1, glow ink x1, kite frame x1, recorder x1, recycled fabric x1, seedlings x1, soil x1, solar film x1, tank x1
Límites honestos: los escenarios no son predicciones; la puntuación es una heurística local que no garantiza viabilidad ni éxito.
```

## Entrada de ejemplo

Consulta [`exemplo/projetos.json`](exemplo/projetos.json) — datos ficticios y fijos, totalmente sin conexión:

```json
{"projects": [{"name": "Shade Sail for Bus Stops", "scenario": "hotter summers in the city",
  "type": "space", "materials": ["recycled fabric", "bamboo", "rope"],
  "effort_hours": 12, "impact": 9, "feasibility": 8}]}
```

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1394","porta":13940}` |
| GET | `/api/demo` | mesa de la demo determinista |
| POST | `/api/atelier` | analiza `{"projects":[...]}` |

## Pruebas

```bash
make test
make check   # pruebas + diff del gráfico byte a byte + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1:13940`, sin conexión, sin telemetría, sin CDN y sin nube. Tus proyectos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage` (`ara1394-lang`).

## Límites honestos

Este atelier ayuda a priorizar prototipos inspirados en escenarios; **los escenarios no son predicciones**, y la puntuación es una **heurística local** que **no garantiza viabilidad ni éxito**. El impacto y la viabilidad son estimaciones tuyas: la mesa solo hace visibles los compromisos.

## Licencia

MIT © 2026 allyxzs. Consulta [LICENSE](LICENSE).
