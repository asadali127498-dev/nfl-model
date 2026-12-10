---
title: NFL Elo Prediction Model
---

# NFL Elo Prediction Model

A from-scratch NFL prediction model, built in Python, evaluated honestly against
Vegas closing lines over the 2026 season. Predictions are posted here **before**
each week's games — timestamped by the git commit history, not editable after
the fact.

- **Margin model:** MAE 10.17 vs Vegas 9.74 on 3 held-out seasons (2023-2025).
- **Totals model:** MAE 10.45 vs Vegas 10.12 on the same held-out seasons.
- Full methodology, every parameter, and every tested idea that *didn't* work
  (a real record of the negative results, not just the wins) is in
  [`PROGRESS.md`](https://github.com/asadali127498-dev/nfl-model/blob/main/PROGRESS.md)
  in the repo.

## How it's doing so far

I graded these straight from the files I posted, against the Vegas closing
line (model / Vegas, and lower is better). The game-by-game breakdown is in the
[scorecard](https://github.com/asadali127498-dev/nfl-model/blob/main/predictions/2026-scorecard.md).

| Games | n | Straight up | Margin MAE | Brier | Total MAE |
|---|---|---|---|---|---|
| Pre-registered (Weeks 1, 3-5, 7-13) | 163 | 107-56 / 111-52 | 9.45 / 9.31 | 0.208 / 0.205 | 11.02 / 10.51 |
| All graded (Weeks 1-5, 7-13) | 178 | 115-63 / 121-57 | 9.71 / 9.56 | 0.211 / 0.208 | 10.92 / 10.48 |

Week 13 was a rough one on margin. Vegas and I both went 8-6 straight up, but they beat me on margin error (9.50 vs my 10.50) and on Brier (0.230 vs 0.236). I did beat them on totals (9.84 vs 11.29), even with KC @ LA finishing at 27 and PHI @ ARI at 77. The rain penalty helped my totals for the third week in a row (7.30 error with it vs 9.74 without, Vegas 8.10). The thunderstorm game that didn't get the penalty (WAS @ TEN) finished at 47 and my total was 48.0, so missing it didn't hurt that time. Across everything I pre-registered I'm still slightly behind Vegas on all four, by small margins (straight up 107-56 vs 111-52, margin 9.45 vs 9.31).

## Week 14 predictions (2026)

Generated 2026-12-10, before kickoff of every game listed. Every week's file
lives in the repo's
[`predictions/`](https://github.com/asadali127498-dev/nfl-model/tree/main/predictions)
folder, and each file's git commit timestamp is the actual proof of when I
posted it.

| Date | Away | Home | Predicted Score | Margin | Home Win % | Total | Favorite |
|---|---|---|---|---|---|---|---|
| 2026-12-10 | MIN | NE | MIN 19.9 - 21.1 NE | +1.2 | 52.9% | 41.0 | NE |
| 2026-12-13 | IND | PHI | IND 21.3 - 22.7 PHI | +1.4 | 53.5% | 44.0 | PHI |
| 2026-12-13 | BUF | GB | BUF 27.7 - 23.8 GB | -3.9 | 40.4% | 51.5 | BUF |
| 2026-12-13 | LA | SF | LA 22.3 - 27.4 SF | +5.1 | 62.5% | 49.6 | SF |
| 2026-12-13 | NYG | SEA | NYG 13.9 - 21.1 SEA | +7.3 | 67.5% | 35.0 | SEA |
| 2026-12-13 | HOU | WAS | HOU 24.6 - 21.6 WAS | -3.0 | 42.6% | 46.2 | HOU |
| 2026-12-13 | DEN | NYJ | DEN 25.1 - 19.6 NYJ | -5.5 | 36.7% | 44.7 | DEN |
| 2026-12-13 | LAC | LV | LAC 18.6 - 22.5 LV | +3.9 | 59.5% | 41.1 | LV |
| 2026-12-13 | TEN | DET | TEN 19.3 - 30.9 DET | +11.7 | 76.7% | 50.2 | DET |
| 2026-12-13 | ATL | CLE | ATL 13.1 - 16.9 CLE | +3.9 | 59.5% | 30.0 | CLE |
| 2026-12-13 | CHI | MIA | CHI 28.6 - 16.5 MIA | -12.1 | 22.5% | 45.1 | CHI |
| 2026-12-13 | KC | CIN | KC 22.5 - 20.7 CIN | -1.9 | 45.3% | 43.2 | KC |
| 2026-12-13 | NO | CAR | NO 15.0 - 19.9 CAR | +4.9 | 62.1% | 34.9 | CAR |
| 2026-12-13 | TB | BAL | TB 23.0 - 23.3 BAL | +0.4 | 50.9% | 46.3 | BAL |
| 2026-12-14 | PIT | JAX | PIT 21.2 - 24.2 JAX | +2.9 | 57.2% | 45.4 | JAX |

All 15 games posted before kickoff, including tonight's MIN @ NE (ARI and DAL are on bye).
Four totals have my 8 point rain penalty (NYG @ SEA, ATL @ CLE, KC @ CIN, NO @ CAR),
and two games with thunderstorms in the forecast (PIT @ JAX and CHI @ MIA) got
no penalty because my check only looks for the words "rain" and "snow." The
details are in the
[week 14 file](https://github.com/asadali127498-dev/nfl-model/blob/main/predictions/2026-week14.md).

### Previous weeks

- [Week 13](https://github.com/asadali127498-dev/nfl-model/blob/main/predictions/2026-week13.md): all 14 games posted before kickoff.
- [Week 12](https://github.com/asadali127498-dev/nfl-model/blob/main/predictions/2026-week12.md): all 16 games posted before kickoff.
- [Week 11](https://github.com/asadali127498-dev/nfl-model/blob/main/predictions/2026-week11.md): all 13 games posted before kickoff.
- [Week 10](https://github.com/asadali127498-dev/nfl-model/blob/main/predictions/2026-week10.md): all 14 games posted before kickoff.
- [Week 9](https://github.com/asadali127498-dev/nfl-model/blob/main/predictions/2026-week09.md): all 15 games posted before kickoff.
- [Week 8](https://github.com/asadali127498-dev/nfl-model/blob/main/predictions/2026-week08.md): all 14 games posted before kickoff.
- [Week 7](https://github.com/asadali127498-dev/nfl-model/blob/main/predictions/2026-week07.md): all 14 games posted before kickoff.
- Week 6: I didn't post predictions for week 6 before the games, so there's nothing to grade. I'm not going to post them after the fact.
- [Week 5](https://github.com/asadali127498-dev/nfl-model/blob/main/predictions/2026-week05.md): all 15 games posted before kickoff.
- [Week 4](https://github.com/asadali127498-dev/nfl-model/blob/main/predictions/2026-week04.md): all 16 games posted before kickoff.
- [Week 3](https://github.com/asadali127498-dev/nfl-model/blob/main/predictions/2026-week03.md): all 16 games posted before kickoff.
- [Week 2](https://github.com/asadali127498-dev/nfl-model/blob/main/predictions/2026-week02.md): I generated this before kickoff but didn't push it until after the games, so it doesn't count as pre-registered. I also never predicted DET @ BUF.
- [Week 1](https://github.com/asadali127498-dev/nfl-model/blob/main/predictions/2026-week01.md): all 16 games posted before kickoff.

## Source

[github.com/asadali127498-dev/nfl-model](https://github.com/asadali127498-dev/nfl-model)

<script data-goatcounter="https://drakemayefan123.goatcounter.com/count"
        async src="//gc.zgo.at/count.js"></script>
