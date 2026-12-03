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
| Pre-registered (Weeks 1, 3-5, 7-12) | 149 | 99-50 / 103-46 | 9.35 / 9.29 | 0.206 / 0.202 | 11.13 / 10.43 |
| All graded (Weeks 1-5, 7-12) | 164 | 107-57 / 113-51 | 9.65 / 9.57 | 0.209 / 0.206 | 11.02 / 10.41 |

Week 12 went pretty well. I went 10-6 straight up to Vegas's 11-5, we were basically tied on margin error (8.19 vs 8.16), and I beat them on Brier (0.205 vs 0.216). My 81.5% pick, TEN @ JAX, went JAX by 17 (I had them by 14.3). The rain penalty helped my totals again too. In the eight games that got it, I missed by 10.60 on average with it vs 14.60 without, and Vegas missed by 11.00. That's two weeks in a row, so I was wrong to think it was hurting me. Across everything I pre-registered I'm still a little behind Vegas on all four, but the gaps are small (margin 9.35 vs 9.29, Brier 0.206 vs 0.202).

## Week 13 predictions (2026)

Generated 2026-12-03, before kickoff of every game listed. Every week's file
lives in the repo's
[`predictions/`](https://github.com/asadali127498-dev/nfl-model/tree/main/predictions)
folder, and each file's git commit timestamp is the actual proof of when I
posted it.

| Date | Away | Home | Predicted Score | Margin | Home Win % | Total | Favorite |
|---|---|---|---|---|---|---|---|
| 2026-12-03 | KC | LA | KC 22.4 - 24.6 LA | +2.1 | 55.3% | 47.0 | LA |
| 2026-12-06 | PHI | ARI | PHI 24.2 - 21.9 ARI | -2.3 | 44.3% | 46.1 | PHI |
| 2026-12-06 | HOU | PIT | HOU 16.8 - 18.1 PIT | +1.3 | 53.2% | 34.8 | PIT |
| 2026-12-06 | BUF | NE | BUF 26.2 - 22.1 NE | -4.1 | 40.0% | 48.3 | BUF |
| 2026-12-06 | CAR | MIN | CAR 19.1 - 22.5 MIN | +3.5 | 58.6% | 41.6 | MIN |
| 2026-12-06 | MIA | DEN | MIA 13.3 - 22.2 DEN | +8.9 | 71.2% | 35.5 | DEN |
| 2026-12-06 | WAS | TEN | WAS 26.8 - 21.2 TEN | -5.6 | 36.3% | 48.0 | WAS |
| 2026-12-06 | GB | NO | GB 23.6 - 20.7 NO | -2.8 | 43.0% | 44.3 | GB |
| 2026-12-06 | SF | NYG | SF 27.8 - 22.1 NYG | -5.8 | 35.9% | 49.9 | SF |
| 2026-12-06 | CIN | CLE | CIN 21.9 - 13.5 CLE | -8.3 | 30.1% | 35.4 | CIN |
| 2026-12-06 | JAX | CHI | JAX 19.7 - 19.6 CHI | -0.1 | 49.7% | 39.3 | JAX |
| 2026-12-06 | DET | ATL | DET 28.8 - 20.6 ATL | -8.2 | 30.4% | 49.3 | DET |
| 2026-12-06 | LAC | TB | LAC 18.2 - 23.9 TB | +5.7 | 63.9% | 42.1 | TB |
| 2026-12-07 | DAL | SEA | DAL 19.0 - 22.7 SEA | +3.7 | 59.1% | 41.7 | SEA |

All 14 games posted before kickoff, including tonight's KC @ LA (BAL, IND, LV, and NYJ are on bye).
Five totals have my 8 point rain/snow penalty (HOU @ PIT, MIA @ DEN, CIN @ CLE,
JAX @ CHI, DAL @ SEA). I also found the opposite problem: WAS @ TEN's forecast
says "Showers And Thunderstorms," but it got no penalty because my check only
looks for the words "rain" and "snow." The details are in the
[week 13 file](https://github.com/asadali127498-dev/nfl-model/blob/main/predictions/2026-week13.md).

### Previous weeks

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
