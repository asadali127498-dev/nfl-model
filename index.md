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
| Pre-registered (Weeks 1, 3-5, 7-14) | 178 | 116-62 / 121-57 | 9.55 / 9.42 | 0.207 / 0.202 | 11.33 / 10.63 |
| All graded (Weeks 1-5, 7-14) | 193 | 124-69 / 131-62 | 9.79 / 9.64 | 0.210 / 0.205 | 11.22 / 10.60 |

Week 14 was a bad one for totals. Vegas went 10-5 straight up and I went 9-6, margin error was basically even (10.66 vs 10.60), and they beat me on Brier (0.173 vs 0.197) and on totals by a lot (11.97 vs 14.75). NO @ CAR went for 87 points and I had 34.9, partly because of the rain penalty. After helping three weeks in a row, the penalty hurt in all four games that got it this time. Across everything I pre-registered I'm still slightly behind Vegas on all four.

## Week 15 predictions (2026)

Generated 2026-12-16, before kickoff of every game listed. Every week's file
lives in the repo's
[`predictions/`](https://github.com/asadali127498-dev/nfl-model/tree/main/predictions)
folder, and each file's git commit timestamp is the actual proof of when I
posted it.

| Date | Away | Home | Predicted Score | Margin | Home Win % | Total | Favorite |
|---|---|---|---|---|---|---|---|
| 2026-12-17 | SF | LAC | SF 30.5 - 18.5 LAC | -12.0 | 22.7% | 49.1 | SF |
| 2026-12-19 | SEA | PHI | SEA 26.6 - 15.6 PHI | -11.0 | 24.6% | 42.2 | SEA |
| 2026-12-19 | CHI | BUF | CHI 19.8 - 22.2 BUF | +2.5 | 56.1% | 42.0 | BUF |
| 2026-12-20 | DET | MIN | DET 21.9 - 21.2 MIN | -0.8 | 48.1% | 43.1 | DET |
| 2026-12-20 | DEN | LV | DEN 24.6 - 17.7 LV | -6.9 | 33.4% | 42.3 | DEN |
| 2026-12-20 | DAL | LA | DAL 23.9 - 28.7 LA | +4.8 | 61.9% | 52.6 | LA |
| 2026-12-20 | NYJ | ARI | NYJ 24.1 - 23.4 ARI | -0.7 | 48.4% | 47.5 | NYJ |
| 2026-12-20 | ATL | WAS | ATL 20.8 - 25.8 WAS | +5.0 | 62.3% | 46.6 | WAS |
| 2026-12-20 | IND | TEN | IND 22.9 - 21.1 TEN | -1.8 | 45.5% | 44.0 | IND |
| 2026-12-20 | BAL | PIT | BAL 19.7 - 24.8 PIT | +5.1 | 62.6% | 44.6 | PIT |
| 2026-12-20 | CLE | NYG | CLE 19.6 - 20.5 NYG | +0.9 | 52.3% | 40.1 | NYG |
| 2026-12-20 | JAX | HOU | JAX 22.8 - 20.4 HOU | -2.4 | 44.0% | 43.2 | JAX |
| 2026-12-20 | MIA | GB | MIA 19.3 - 28.7 GB | +9.4 | 72.1% | 48.0 | GB |
| 2026-12-20 | CIN | CAR | CIN 27.8 - 25.3 CAR | -2.5 | 43.8% | 53.1 | CIN |
| 2026-12-20 | NO | TB | NO 17.8 - 23.3 TB | +5.5 | 63.4% | 41.0 | TB |
| 2026-12-21 | NE | KC | NE 20.7 - 25.8 KC | +5.1 | 62.6% | 46.4 | KC |

All 16 games posted before kickoff, including Thursday night's SF @ LAC and the two Saturday games.
Only CHI @ BUF got the rain/snow penalty this week. The details are in the
[week 15 file](https://github.com/asadali127498-dev/nfl-model/blob/main/predictions/2026-week15.md).

### Previous weeks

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
