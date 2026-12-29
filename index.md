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
| Pre-registered (Weeks 1, 3-5, 7-16) | 210 | 137-73 / 144-66 | 9.39 / 9.20 | 0.208 / 0.202 | 11.13 / 10.39 |
| All graded (Weeks 1-5, 7-16) | 225 | 145-80 / 154-71 | 9.61 / 9.41 | 0.210 / 0.205 | 11.05 / 10.38 |

Week 16 was a rough one against Vegas. They went 14-2 straight up to my 11-5, and beat me on margin error (7.66 vs my 8.73) and on Brier (0.165 vs 0.213). Totals were the one bright spot, basically even (10.90 vs 10.75), and the rain penalty helped in 3 of its 4 games. Across everything I pre-registered I'm now 7 games behind Vegas straight up (137-73 vs 144-66) and a little behind on the rest (margin 9.39 vs 9.20, Brier 0.208 vs 0.202).

## Week 17 predictions (2026)

Generated 2026-12-29, before kickoff of every game listed. Every week's file
lives in the repo's
[`predictions/`](https://github.com/asadali127498-dev/nfl-model/tree/main/predictions)
folder, and each file's git commit timestamp is the actual proof of when I
posted it.

| Date | Away | Home | Predicted Score | Margin | Home Win % | Total | Favorite |
|---|---|---|---|---|---|---|---|
| 2026-12-31 | BAL | CIN | BAL 22.0 - 28.5 CIN | +6.5 | 65.8% | 50.4 | CIN |
| 2027-01-02 | WAS | JAX | WAS 20.1 - 27.3 JAX | +7.2 | 67.4% | 47.4 | JAX |
| 2027-01-02 | KC | LAC | KC 24.6 - 17.0 LAC | -7.6 | 31.7% | 41.7 | KC |
| 2027-01-03 | DEN | NE | DEN 22.7 - 22.3 NE | -0.4 | 49.0% | 45.0 | DEN |
| 2027-01-03 | DET | CHI | DET 23.2 - 25.0 CHI | +1.8 | 54.5% | 48.1 | CHI |
| 2027-01-03 | LV | ARI | LV 24.5 - 21.8 ARI | -2.8 | 43.1% | 46.3 | LV |
| 2027-01-03 | PIT | TEN | PIT 22.9 - 20.3 TEN | -2.5 | 43.7% | 43.2 | PIT |
| 2027-01-03 | LA | TB | LA 24.5 - 21.0 TB | -3.5 | 41.5% | 45.5 | LA |
| 2027-01-03 | PHI | SF | PHI 13.8 - 26.7 SF | +12.9 | 78.9% | 40.5 | SF |
| 2027-01-03 | BUF | MIA | BUF 31.6 - 18.1 MIA | -13.5 | 20.0% | 49.7 | BUF |
| 2027-01-03 | NYG | DAL | NYG 24.5 - 26.6 DAL | +2.2 | 55.4% | 51.1 | DAL |
| 2027-01-03 | IND | CLE | IND 17.9 - 20.8 CLE | +2.9 | 57.3% | 38.6 | CLE |
| 2027-01-03 | SEA | CAR | SEA 24.1 - 21.7 CAR | -2.4 | 44.0% | 45.9 | SEA |
| 2027-01-03 | NO | ATL | NO 21.3 - 18.7 ATL | -2.6 | 43.5% | 40.0 | NO |
| 2027-01-03 | MIN | NYJ | MIN 15.8 - 16.9 NYJ | +1.0 | 52.6% | 32.7 | NYJ |
| 2027-01-04 | HOU | GB | HOU 17.2 - 20.2 GB | +3.0 | 57.6% | 37.4 | GB |

All 16 games posted before kickoff, including Thursday night's BAL @ CIN. The games on Jan 2 to 4 have 2027 dates, but they're still part of the 2026 season.
Three totals have my rain/snow penalty (PHI @ SF, MIN @ NYJ, HOU @ GB). The details are in the
[week 17 file](https://github.com/asadali127498-dev/nfl-model/blob/main/predictions/2026-week17.md).

### Previous weeks

- [Week 16](https://github.com/asadali127498-dev/nfl-model/blob/main/predictions/2026-week16.md): all 16 games posted before kickoff.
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
