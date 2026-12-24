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
| Pre-registered (Weeks 1, 3-5, 7-15) | 194 | 126-68 / 130-64 | 9.45 / 9.33 | 0.207 / 0.206 | 11.15 / 10.36 |
| All graded (Weeks 1-5, 7-15) | 209 | 134-75 / 140-69 | 9.68 / 9.55 | 0.210 / 0.208 | 11.06 / 10.35 |

Week 15 was my best week against Vegas in a while. I went 10-6 straight up to their 9-7, which is the first week I've beaten them straight up since week 5. My margin error was slightly better (8.34 vs 8.41) and my Brier was much better (0.209 vs 0.244). Totals were my weak spot (9.15 vs 7.38), and the one snow penalty (CHI @ BUF) hurt, since I had 42.0 and it finished at 62. Across everything I pre-registered I'm still a little behind Vegas, but the Brier gap is almost gone (0.207 vs 0.206).

## Week 16 predictions (2026)

Generated 2026-12-24, before kickoff of every game listed. Every week's file
lives in the repo's
[`predictions/`](https://github.com/asadali127498-dev/nfl-model/tree/main/predictions)
folder, and each file's git commit timestamp is the actual proof of when I
posted it.

| Date | Away | Home | Predicted Score | Margin | Home Win % | Total | Favorite |
|---|---|---|---|---|---|---|---|
| 2026-12-24 | HOU | PHI | HOU 20.0 - 14.8 PHI | -5.2 | 37.3% | 34.7 | HOU |
| 2026-12-25 | GB | CHI | GB 21.3 - 25.4 CHI | +4.1 | 60.0% | 46.8 | CHI |
| 2026-12-25 | BUF | DEN | BUF 27.1 - 22.8 DEN | -4.2 | 39.5% | 49.9 | BUF |
| 2026-12-25 | LA | SEA | LA 15.2 - 19.6 SEA | +4.4 | 60.7% | 34.8 | SEA |
| 2026-12-26 | CIN | IND | CIN 26.6 - 23.3 IND | -3.3 | 41.7% | 49.9 | CIN |
| 2026-12-26 | WAS | MIN | WAS 18.6 - 23.5 MIN | +5.0 | 62.2% | 42.1 | MIN |
| 2026-12-27 | JAX | DAL | JAX 28.6 - 23.8 DAL | -4.7 | 38.3% | 52.4 | JAX |
| 2026-12-27 | CAR | PIT | CAR 19.6 - 19.1 PIT | -0.5 | 48.8% | 38.7 | CAR |
| 2026-12-27 | SF | KC | SF 27.4 - 23.8 KC | -3.6 | 41.1% | 51.1 | SF |
| 2026-12-27 | NE | NYJ | NE 23.5 - 20.6 NYJ | -2.9 | 42.8% | 44.2 | NE |
| 2026-12-27 | TEN | LV | TEN 23.2 - 23.2 LV | -0.0 | 49.9% | 46.4 | LV |
| 2026-12-27 | LAC | MIA | LAC 22.7 - 20.8 MIA | -1.9 | 45.3% | 43.4 | LAC |
| 2026-12-27 | CLE | BAL | CLE 15.3 - 16.8 BAL | +1.6 | 53.9% | 32.1 | BAL |
| 2026-12-27 | TB | ATL | TB 20.9 - 20.9 ATL | +0.0 | 50.0% | 41.8 | ATL |
| 2026-12-27 | ARI | NO | ARI 19.8 - 24.6 NO | +4.9 | 62.0% | 44.4 | NO |
| 2026-12-28 | NYG | DET | NYG 21.6 - 28.7 DET | +7.0 | 67.0% | 50.3 | DET |

All 16 games posted before kickoff, including tonight's HOU @ PHI and the three Christmas Day games.
Four totals have my rain/snow penalty (HOU @ PHI, LA @ SEA, CAR @ PIT, CLE @ BAL),
and LAC @ MIA has thunderstorms in the forecast but got none because my check
only looks for the words "rain" and "snow." The details are in the
[week 16 file](https://github.com/asadali127498-dev/nfl-model/blob/main/predictions/2026-week16.md).

### Previous weeks

- [Week 15](https://github.com/asadali127498-dev/nfl-model/blob/main/predictions/2026-week15.md): all 16 games posted before kickoff.
- [Week 14](https://github.com/asadali127498-dev/nfl-model/blob/main/predictions/2026-week14.md): all 15 games posted before kickoff.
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
