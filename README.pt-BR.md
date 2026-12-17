<p align="center"><img src="assets/demo.gif" alt="Demo do ARA 1394" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo do ARA 1394" width="120"></p>

# ARA 1394 — Ateliê de Futuros Possíveis

**Projetos inspirados em futuros possíveis, organizados numa mesa de protótipos coral amanhecer — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1394/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1394 transforma projetos inspirados em futuros possíveis numa mesa de protótipos priorizada. Cada projeto traz um cenário, um tipo, materiais, esforço em horas, impacto (0–10) e viabilidade (0–10). O ateliê calcula um score heurístico (0–100: impacto pesa 60, viabilidade 40, esforço penaliza até 20 pontos), uma banda de prioridade, uma fase sugerida (ideia / protótipo / teste), um plano de bancada em passos e agrega os materiais de toda a mesa.

- Mesa de protótipos com colunas ideia / protótipo / teste e cartões de projeto
- Clique num cartão para ver o plano de bancada; materiais agregados com contagem
- Gráfico de scores gerado pelo próprio código (`grafico`)
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline (data de referência 2026-12-17)

## Interface

![ARA 1394](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Como rodar

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1394 demo                 # adicione --lang pt ou --lang es
./bin/ara1394 atelier exemplo/projetos.json
./bin/ara1394 grafico assets/grafico.svg
./bin/ara1394 serve                # http://127.0.0.1:13940
make check
```

## Demo determinística

```text
ARA 1394 — Ateliê de Futuros Possíveis (demo, 2026-12-17)
- Shade Sail for Bus Stops     score  83.0  alta    teste         12 h  hotter summers in the city
- Night Sky Postcards          score  70.5  alta    teste          6 h  cities rediscovering dark skies
- Rainwater Reading Bench      score  70.0  alta    protótipo     24 h  water scarcity with sudden storms
- Grandparent Story Booth      score  69.0  média   protótipo     36 h  aging neighborhoods, living memory
- Micro Forest Kit             score  56.0  média   ideia         80 h  streets that cool themselves
- Solar Kite Signal            score  39.0  baixa   ideia         60 h  off-grid festivals and blackouts
6 projetos · 218.0 h no total · score médio 64.6 · 4 prontos p/ prototipar
materiais: bamboo x2, reclaimed wood x2, rope x2, LEDs x1, card stock x1, fabric x1, filter mesh x1, glow ink x1, kite frame x1, recorder x1, recycled fabric x1, seedlings x1, soil x1, solar film x1, tank x1
Limites honestos: cenários não são previsões; o score é uma heurística local que não garante viabilidade nem sucesso.
```

## Entrada de exemplo

Veja [`exemplo/projetos.json`](exemplo/projetos.json) — dados fictícios e fixos, totalmente offline:

```json
{"projects": [{"name": "Shade Sail for Bus Stops", "scenario": "hotter summers in the city",
  "type": "space", "materials": ["recycled fabric", "bamboo", "rope"],
  "effort_hours": 12, "impact": 9, "feasibility": 8}]}
```

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1394","porta":13940}` |
| GET | `/api/demo` | mesa da demo determinística |
| POST | `/api/atelier` | analisa `{"projects":[...]}` |

## Testes

```bash
make test
make check   # testes + diff do gráfico byte a byte + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1:13940`, offline, sem telemetria, sem CDN e sem nuvem. Seus projetos nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage` (`ara1394-lang`).

## Limites honestos

Este ateliê ajuda a priorizar protótipos inspirados em cenários; **cenários não são previsões**, e o score é uma **heurística local** que **não garante viabilidade nem sucesso**. Impacto e viabilidade são estimativas suas — a mesa só torna os trade-offs visíveis.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
