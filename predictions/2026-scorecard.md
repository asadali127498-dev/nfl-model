# 2026 Scorecard

Updated 2026-12-29T16:49:19 (local time). I graded every number here from the prediction files exactly as I posted them, not from a re-run of the model. The Vegas numbers are the closing line from nflverse, and the Vegas win % is the moneyline with the vig taken out.

Each cell is model / Vegas, and lower is better for MAE and Brier. For reference, my margin MAE over the 2023-2025 test seasons was 10.17 and Vegas was 9.74. I don't think a couple of weeks says much of anything yet, so I'm treating this as a running tally.

| Games | n | Straight up | Margin MAE | Brier | Total MAE | Closer than Vegas |
|---|---|---|---|---|---|---|
| Pre-registered only | 210 | 137-73 / 144-66 | 9.39 / 9.20 | 0.208 / 0.202 | 11.13 / 10.39 | 100 of 210 |
| All graded games | 225 | 145-80 / 154-71 | 9.61 / 9.41 | 0.210 / 0.205 | 11.05 / 10.38 | 109 of 225 |
| Week 1 | 16 | 10-6 / 12-4 | 11.82 / 11.28 | 0.232 / 0.214 | 12.24 / 11.69 | 6 of 16 |
| Week 2 (not pre-registered) | 15 | 8-7 / 10-5 | 12.63 / 12.33 | 0.242 / 0.239 | 9.87 / 10.23 | 9 of 15 |
| Week 3 | 16 | 9-7 / 9-7 | 7.96 / 8.09 | 0.218 / 0.254 | 11.04 / 10.94 | 8 of 16 |
| Week 4 | 16 | 10-6 / 9-7 | 6.22 / 7.31 | 0.200 / 0.219 | 12.14 / 9.62 | 11 of 16 |
| Week 5 | 15 | 10-5 / 9-6 | 9.65 / 10.40 | 0.194 / 0.212 | 10.67 / 10.17 | 8 of 15 |
| Week 7 | 14 | 7-7 / 10-4 | 11.01 / 10.07 | 0.253 / 0.231 | 9.59 / 10.43 | 5 of 14 |
| Week 8 | 14 | 11-3 / 11-3 | 10.56 / 10.82 | 0.187 / 0.181 | 12.99 / 11.29 | 9 of 14 |
| Week 9 | 15 | 14-1 / 14-1 | 9.36 / 8.80 | 0.164 / 0.121 | 12.40 / 10.10 | 6 of 15 |
| Week 10 | 14 | 9-5 / 9-5 | 10.32 / 10.36 | 0.208 / 0.184 | 8.51 / 8.36 | 9 of 14 |
| Week 11 | 13 | 9-4 / 9-4 | 8.78 / 7.77 | 0.194 / 0.183 | 9.91 / 10.81 | 5 of 13 |
| Week 12 | 16 | 10-6 / 11-5 | 8.19 / 8.16 | 0.205 / 0.216 | 11.33 / 10.81 | 8 of 16 |
| Week 13 | 14 | 8-6 / 8-6 | 10.50 / 9.50 | 0.236 / 0.230 | 9.84 / 11.29 | 4 of 14 |
| Week 14 | 15 | 9-6 / 10-5 | 10.66 / 10.60 | 0.197 / 0.173 | 14.75 / 11.97 | 7 of 15 |
| Week 15 | 16 | 10-6 / 9-7 | 8.34 / 8.41 | 0.209 / 0.244 | 9.15 / 7.38 | 8 of 16 |
| Week 16 | 16 | 11-5 / 14-2 | 8.73 / 7.66 | 0.213 / 0.165 | 10.90 / 10.75 | 6 of 16 |

Pre-registered means I committed that week's file before the game kicked off. I pushed the Week 2 file after its games were already played, so I'm still grading it to keep the record complete, but it doesn't count toward the top row.

## Week 1

File first committed 2026-09-09 07:02 UTC-04:00.

| Game | Final | Model margin | Vegas line | Result | Model err | Vegas err | Model win % | Vegas win % | SU pick |
|---|---|---|---|---|---|---|---|---|---|
| NE @ SEA | NE 10 - 13 SEA | +2.1 | +3.0 | +3 | 0.9 | 0.0 | 55.2% | 60.0% | SEA (yes) |
| SF @ LA | SF 27 - 7 LA | +2.6 | +3.5 | -20 | 22.6 | 23.5 | 56.4% | 65.7% | LA (no) |
| NYJ @ TEN | NYJ 23 - 10 TEN | +3.5 | +1.5 | -13 | 16.5 | 14.5 | 58.8% | 51.7% | TEN (no) |
| ATL @ PIT | ATL 13 - 20 PIT | +3.0 | +6.5 | +7 | 4.0 | 0.5 | 57.4% | 71.8% | PIT (yes) |
| BAL @ IND | BAL 41 - 23 IND | -1.5 | -3.0 | -18 | 16.5 | 15.0 | 46.2% | 40.7% | BAL (yes) |
| BUF @ HOU | BUF 36 - 31 HOU | +0.4 | -1.5 | -5 | 5.4 | 3.5 | 51.0% | 49.6% | HOU (no) |
| NO @ DET | NO 30 - 31 DET | +7.0 | +7.0 | +1 | 6.0 | 6.0 | 67.0% | 73.4% | DET (yes) |
| TB @ CIN | TB 27 - 33 CIN | +3.0 | +3.5 | +6 | 3.0 | 2.5 | 57.6% | 64.5% | CIN (yes) |
| CHI @ CAR | CHI 59 - 37 CAR | -2.9 | -3.0 | -22 | 19.1 | 19.0 | 42.7% | 40.0% | CHI (yes) |
| CLE @ JAX | CLE 10 - 34 JAX | +10.3 | +8.5 | +24 | 13.7 | 15.5 | 74.0% | 79.1% | JAX (yes) |
| WAS @ PHI | WAS 22 - 24 PHI | +3.5 | +6.0 | +2 | 1.5 | 4.0 | 58.7% | 68.1% | PHI (yes) |
| GB @ MIN | GB 22 - 39 MIN | +2.7 | +1.5 | +17 | 14.3 | 15.5 | 56.7% | 53.2% | MIN (yes) |
| ARI @ LAC | ARI 26 - 14 LAC | +5.8 | +8.5 | -12 | 17.8 | 20.5 | 64.1% | 78.7% | LAC (no) |
| MIA @ LV | MIA 13 - 27 LV | -3.2 | +3.0 | +14 | 17.2 | 11.0 | 42.0% | 60.4% | MIA (no) |
| DAL @ NYG | DAL 20 - 28 NYG | +1.3 | -3.0 | +8 | 6.7 | 11.0 | 53.2% | 40.0% | NYG (yes) |
| DEN @ KC | DEN 10 - 31 KC | -2.9 | +2.5 | +21 | 23.9 | 18.5 | 42.7% | 54.3% | DEN (no) |

## Week 2

File first committed 2026-09-24 19:17 UTC-04:00.

| Game | Final | Model margin | Vegas line | Result | Model err | Vegas err | Model win % | Vegas win % | SU pick |
|---|---|---|---|---|---|---|---|---|---|
| PHI @ TEN | PHI 24 - 20 TEN | -5.9 | -7.0 | -4 | 1.9 | 3.0 | 35.5% | 26.6% | PHI (yes) |
| MIN @ CHI | MIN 9 - 3 CHI | +2.7 | +4.5 | -6 | 8.7 | 10.5 | 56.8% | 65.7% | CHI (no) |
| GB @ NYJ | GB 20 - 17 NYJ | -5.3 | -3.5 | -3 | 2.3 | 0.5 | 37.0% | 37.8% | GB (yes) |
| PIT @ NE | PIT 3 - 20 NE | +4.7 | +4.5 | +17 | 12.3 | 12.5 | 61.6% | 66.4% | NE (yes) |
| CIN @ HOU | CIN 20 - 6 HOU | +1.4 | +3.0 | -14 | 15.4 | 17.0 | 53.5% | 57.2% | HOU (no) |
| NO @ BAL | NO 24 - 17 BAL | +7.0 | +8.5 | -7 | 14.0 | 15.5 | 67.0% | 75.7% | BAL (no) |
| CAR @ ATL | CAR 34 - 3 ATL | +2.5 | -2.5 | -31 | 33.5 | 28.5 | 56.1% | 41.7% | ATL (no) |
| CLE @ TB | CLE 23 - 19 TB | +4.9 | +8.5 | -4 | 8.9 | 12.5 | 62.0% | 77.7% | TB (no) |
| JAX @ DEN | JAX 13 - 20 DEN | -4.1 | +2.5 | +7 | 11.1 | 4.5 | 39.9% | 57.2% | JAX (no) |
| LV @ LAC | LV 26 - 14 LAC | +4.4 | +6.5 | -12 | 16.4 | 18.5 | 60.8% | 73.4% | LAC (no) |
| MIA @ SF | MIA 13 - 35 SF | +10.9 | +12.5 | +22 | 11.1 | 9.5 | 75.1% | 86.3% | SF (yes) |
| WAS @ DAL | WAS 20 - 37 DAL | +0.4 | +3.5 | +17 | 16.6 | 13.5 | 51.0% | 65.7% | DAL (yes) |
| SEA @ ARI | SEA 31 - 7 ARI | -6.1 | -3.5 | -24 | 17.9 | 20.5 | 35.1% | 34.3% | SEA (yes) |
| IND @ KC | IND 30 - 33 KC | +4.5 | +6.0 | +3 | 1.5 | 3.0 | 61.1% | 69.6% | KC (yes) |
| NYG @ LA | NYG 6 - 28 LA | +4.1 | +6.5 | +22 | 17.9 | 15.5 | 60.0% | 71.8% | LA (yes) |

## Week 3

File first committed 2026-09-24 19:17 UTC-04:00.

| Game | Final | Model margin | Vegas line | Result | Model err | Vegas err | Model win % | Vegas win % | SU pick |
|---|---|---|---|---|---|---|---|---|---|
| ATL @ GB | ATL 35 - 14 GB | +3.3 | +4.5 | -21 | 24.3 | 25.5 | 58.1% | 66.9% | GB (no) |
| SEA @ WAS | SEA 31 - 33 WAS | -6.9 | -8.5 | +2 | 8.9 | 10.5 | 33.4% | 22.8% | SEA (no) |
| CIN @ PIT | CIN 27 - 30 PIT | -1.0 | -3.5 | +3 | 4.0 | 6.5 | 47.4% | 38.4% | CIN (no) |
| NYJ @ DET | NYJ 24 - 31 DET | +8.7 | +7.0 | +7 | 1.7 | 0.0 | 70.6% | 73.4% | DET (yes) |
| KC @ MIA | KC 24 - 10 MIA | -5.5 | -10.0 | -14 | 8.5 | 4.0 | 36.5% | 17.8% | KC (yes) |
| NE @ JAX | NE 6 - 35 JAX | +0.8 | +3.0 | +29 | 28.2 | 26.0 | 52.0% | 59.3% | JAX (yes) |
| HOU @ IND | HOU 17 - 19 IND | -0.2 | -1.5 | +2 | 2.2 | 3.5 | 49.4% | 46.8% | HOU (no) |
| CAR @ CLE | CAR 18 - 21 CLE | -1.5 | -2.5 | +3 | 4.5 | 5.5 | 46.3% | 44.9% | CAR (no) |
| LAC @ BUF | LAC 16 - 24 BUF | +9.4 | +7.0 | +8 | 1.4 | 1.0 | 72.1% | 73.4% | BUF (yes) |
| TEN @ NYG | TEN 7 - 12 NYG | +5.2 | +2.5 | +5 | 0.2 | 2.5 | 62.7% | 54.3% | NYG (yes) |
| MIN @ TB | MIN 23 - 16 TB | -3.8 | -1.5 | -7 | 3.2 | 5.5 | 40.7% | 49.6% | MIN (yes) |
| ARI @ SF | ARI 30 - 36 SF | +11.7 | +7.5 | +6 | 5.7 | 1.5 | 76.8% | 76.6% | SF (yes) |
| LV @ NO | LV 35 - 27 NO | +3.6 | +3.5 | -8 | 11.6 | 11.5 | 58.8% | 63.1% | NO (no) |
| BAL @ DAL | BAL 34 - 31 DAL | -1.7 | -3.0 | -3 | 1.3 | 0.0 | 45.7% | 39.6% | BAL (yes) |
| LA @ DEN | LA 26 - 30 DEN | -0.6 | +1.5 | +4 | 4.6 | 2.5 | 48.5% | 50.4% | LA (no) |
| PHI @ CHI | PHI 7 - 27 CHI | +2.9 | -3.5 | +20 | 17.1 | 23.5 | 57.3% | 36.3% | CHI (yes) |

## Week 4

File first committed 2026-09-30 20:36 UTC-04:00.

| Game | Final | Model margin | Vegas line | Result | Model err | Vegas err | Model win % | Vegas win % | SU pick |
|---|---|---|---|---|---|---|---|---|---|
| PIT @ CLE | PIT 24 - 27 CLE | -2.6 | -2.5 | +3 | 5.6 | 5.5 | 43.5% | 42.8% | PIT (no) |
| IND @ WAS | IND 30 - 13 WAS | +1.1 | -4.5 | -17 | 18.1 | 12.5 | 52.8% | 33.1% | WAS (no) |
| GB @ TB | GB 17 - 14 TB | +0.3 | -3.0 | -3 | 3.3 | 0.0 | 50.6% | 41.7% | TB (no) |
| LA @ PHI | LA 24 - 20 PHI | -3.3 | -3.5 | -4 | 0.7 | 0.5 | 41.9% | 36.3% | LA (yes) |
| ARI @ NYG | ARI 24 - 36 NYG | +2.0 | -2.5 | +12 | 10.0 | 14.5 | 54.9% | 44.9% | NYG (yes) |
| JAX @ CIN | JAX 22 - 17 CIN | -3.1 | +2.5 | -5 | 1.9 | 7.5 | 42.3% | 57.2% | JAX (yes) |
| NYJ @ CHI | NYJ 12 - 23 CHI | +8.4 | +3.5 | +11 | 2.6 | 7.5 | 70.1% | 63.1% | CHI (yes) |
| NE @ BUF | NE 29 - 26 BUF | +3.1 | +7.0 | -3 | 6.1 | 10.0 | 57.7% | 74.4% | BUF (no) |
| TEN @ BAL | TEN 18 - 24 BAL | +10.6 | +11.5 | +6 | 4.6 | 5.5 | 74.5% | 85.2% | BAL (yes) |
| DAL @ HOU | DAL 34 - 30 HOU | +0.9 | +3.0 | -4 | 4.9 | 7.0 | 52.2% | 58.3% | HOU (no) |
| MIA @ MIN | MIA 10 - 15 MIN | +9.7 | +10.0 | +5 | 4.7 | 5.0 | 72.7% | 80.8% | MIN (yes) |
| DEN @ SF | DEN 14 - 24 SF | +5.2 | +3.0 | +10 | 4.8 | 7.0 | 62.7% | 60.0% | SF (yes) |
| LAC @ SEA | LAC 23 - 30 SEA | +9.3 | +7.0 | +7 | 2.3 | 0.0 | 71.9% | 74.4% | SEA (yes) |
| KC @ LV | KC 30 - 27 LV | -3.4 | -4.5 | -3 | 0.4 | 1.5 | 41.5% | 33.6% | KC (yes) |
| DET @ CAR | DET 26 - 32 CAR | -3.1 | -4.5 | +6 | 9.1 | 10.5 | 42.2% | 33.6% | DET (no) |
| ATL @ NO | ATL 45 - 24 NO | -0.6 | +1.5 | -21 | 20.4 | 22.5 | 48.4% | 51.7% | ATL (yes) |

## Week 5

File first committed 2026-10-06 19:37 UTC-04:00.

| Game | Final | Model margin | Vegas line | Result | Model err | Vegas err | Model win % | Vegas win % | SU pick |
|---|---|---|---|---|---|---|---|---|---|
| TB @ DAL | TB 24 - 16 DAL | +5.1 | +9.5 | -8 | 13.1 | 17.5 | 62.5% | 80.8% | DAL (no) |
| PHI @ JAX | PHI 17 - 19 JAX | +8.5 | +7.5 | +2 | 6.5 | 5.5 | 70.3% | 76.0% | JAX (yes) |
| NYG @ WAS | NYG 27 - 27 WAS | -0.4 | +3.5 | +0 | 0.4 | 3.5 | 49.0% | 61.6% | NYG (no) |
| HOU @ TEN | HOU 26 - 3 TEN | -3.9 | -6.5 | -23 | 19.1 | 16.5 | 40.3% | 27.4% | HOU (yes) |
| CIN @ MIA | CIN 31 - 24 MIA | -5.9 | -7.0 | -7 | 1.1 | 0.0 | 35.7% | 25.2% | CIN (yes) |
| CLE @ NYJ | CLE 12 - 17 NYJ | -0.4 | +2.5 | +5 | 5.4 | 2.5 | 49.1% | 56.3% | CLE (no) |
| MIN @ NO | MIN 23 - 13 NO | -4.4 | -2.5 | -10 | 5.6 | 7.5 | 39.1% | 43.7% | MIN (yes) |
| LV @ NE | LV 17 - 45 NE | +6.8 | +3.5 | +28 | 21.2 | 24.5 | 66.5% | 61.6% | NE (yes) |
| IND @ PIT | IND 22 - 34 PIT | +0.7 | +3.0 | +12 | 11.3 | 9.0 | 51.7% | 59.3% | PIT (yes) |
| CHI @ GB | CHI 7 - 31 GB | -2.8 | -1.5 | +24 | 26.8 | 25.5 | 43.1% | 46.8% | CHI (no) |
| DEN @ LAC | DEN 23 - 17 LAC | -3.6 | -3.5 | -6 | 2.4 | 2.5 | 41.2% | 36.9% | DEN (yes) |
| SF @ SEA | SF 32 - 29 SEA | -0.8 | +3.0 | -3 | 2.2 | 6.0 | 48.0% | 60.0% | SF (yes) |
| DET @ ARI | DET 45 - 21 ARI | -4.6 | -5.5 | -24 | 19.4 | 18.5 | 38.7% | 30.4% | DET (yes) |
| BAL @ ATL | BAL 30 - 23 ATL | -0.4 | +3.5 | -7 | 6.6 | 10.5 | 48.9% | 60.9% | BAL (yes) |
| BUF @ LA | BUF 37 - 34 LA | +0.6 | +3.5 | -3 | 3.6 | 6.5 | 51.4% | 62.2% | LA (no) |

## Week 7

File first committed 2026-10-20 19:33 UTC-04:00.

| Game | Final | Model margin | Vegas line | Result | Model err | Vegas err | Model win % | Vegas win % | SU pick |
|---|---|---|---|---|---|---|---|---|---|
| NE @ CHI | NE 24 - 30 CHI | -0.0 | +3.0 | +6 | 6.0 | 3.0 | 49.9% | 58.3% | NE (no) |
| PIT @ NO | PIT 16 - 10 NO | -3.1 | -3.0 | -6 | 2.9 | 3.0 | 42.3% | 40.7% | PIT (yes) |
| CLE @ TEN | CLE 27 - 24 TEN | -1.5 | -1.5 | -3 | 1.5 | 1.5 | 46.2% | 45.7% | CLE (yes) |
| MIA @ NYJ | MIA 28 - 25 NYJ | +3.0 | +3.5 | -3 | 6.0 | 6.5 | 57.4% | 65.7% | NYJ (no) |
| NYG @ HOU | NYG 27 - 21 HOU | +5.9 | +10.0 | -6 | 11.9 | 16.0 | 64.4% | 80.4% | HOU (no) |
| TB @ CAR | TB 43 - 13 CAR | +4.0 | +3.0 | -30 | 34.0 | 33.0 | 59.8% | 60.0% | CAR (no) |
| CIN @ BAL | CIN 35 - 13 BAL | +1.8 | -3.0 | -22 | 23.8 | 19.0 | 54.4% | 40.7% | BAL (no) |
| SF @ ATL | SF 20 - 29 ATL | -5.4 | -2.5 | +9 | 14.4 | 11.5 | 36.7% | 41.7% | SF (no) |
| IND @ MIN | IND 10 - 16 MIN | +5.1 | +6.5 | +6 | 0.9 | 0.5 | 62.6% | 73.4% | MIN (yes) |
| DEN @ ARI | DEN 30 - 16 ARI | -4.7 | -4.5 | -14 | 9.3 | 9.5 | 38.6% | 33.1% | DEN (yes) |
| LA @ LV | LA 35 - 21 LV | -3.3 | -3.5 | -14 | 10.7 | 10.5 | 41.9% | 38.4% | LA (yes) |
| GB @ DET | GB 17 - 20 DET | +3.2 | +3.5 | +3 | 0.2 | 0.5 | 58.0% | 63.1% | DET (yes) |
| KC @ SEA | KC 3 - 20 SEA | +2.1 | +3.0 | +17 | 14.9 | 14.0 | 55.2% | 59.3% | SEA (yes) |
| DAL @ PHI | DAL 38 - 21 PHI | +0.6 | -4.5 | -17 | 17.6 | 12.5 | 51.5% | 33.6% | PHI (no) |

## Week 8

File first committed 2026-10-27 17:37 UTC-04:00.

| Game | Final | Model margin | Vegas line | Result | Model err | Vegas err | Model win % | Vegas win % | SU pick |
|---|---|---|---|---|---|---|---|---|---|
| CAR @ GB | CAR 19 - 27 GB | +5.1 | +3.5 | +8 | 2.9 | 4.5 | 62.5% | 63.1% | GB (yes) |
| ATL @ TB | ATL 0 - 16 TB | +0.1 | +2.5 | +16 | 15.9 | 13.5 | 50.2% | 54.3% | TB (yes) |
| CLE @ PIT | CLE 6 - 27 PIT | +5.9 | +3.5 | +21 | 15.1 | 17.5 | 64.3% | 63.7% | PIT (yes) |
| IND @ JAX | IND 7 - 42 JAX | +7.4 | +10.0 | +35 | 27.6 | 25.0 | 67.7% | 79.6% | JAX (yes) |
| MIN @ DET | MIN 15 - 19 DET | +2.6 | +3.0 | +4 | 1.4 | 1.0 | 56.4% | 60.4% | DET (yes) |
| ARI @ DAL | ARI 33 - 30 DAL | +6.6 | +7.0 | -3 | 9.6 | 10.0 | 65.9% | 74.1% | DAL (no) |
| TEN @ CIN | TEN 36 - 43 CIN | +11.2 | +13.5 | +7 | 4.2 | 6.5 | 75.7% | 86.3% | CIN (yes) |
| BAL @ BUF | BAL 10 - 36 BUF | +5.7 | +3.0 | +26 | 20.3 | 23.0 | 63.9% | 59.3% | BUF (yes) |
| LV @ NYJ | LV 38 - 33 NYJ | +1.2 | +1.5 | -5 | 6.2 | 6.5 | 53.0% | 53.2% | NYJ (no) |
| LAC @ LA | LAC 9 - 24 LA | +8.2 | +6.5 | +15 | 6.8 | 8.5 | 69.5% | 71.0% | LA (yes) |
| NE @ MIA | NE 24 - 19 MIA | -7.3 | -7.0 | -5 | 2.3 | 2.0 | 32.3% | 25.6% | NE (yes) |
| KC @ DEN | KC 24 - 28 DEN | +2.4 | +1.5 | +4 | 1.6 | 2.5 | 56.0% | 50.4% | DEN (yes) |
| PHI @ WAS | PHI 10 - 27 WAS | +2.6 | +6.0 | +17 | 14.4 | 11.0 | 56.4% | 70.5% | WAS (yes) |
| CHI @ SEA | CHI 34 - 17 SEA | +2.5 | +3.0 | -17 | 19.5 | 20.0 | 56.2% | 60.0% | SEA (no) |

## Week 9

File first committed 2026-11-03 17:41 UTC-05:00.

| Game | Final | Model margin | Vegas line | Result | Model err | Vegas err | Model win % | Vegas win % | SU pick |
|---|---|---|---|---|---|---|---|---|---|
| JAX @ BAL | JAX 33 - 10 BAL | -4.7 | -8.5 | -23 | 18.3 | 14.5 | 38.4% | 21.3% | JAX (yes) |
| CIN @ ATL | CIN 34 - 17 ATL | -3.4 | -3.0 | -17 | 13.6 | 14.0 | 41.6% | 38.4% | CIN (yes) |
| LA @ WAS | LA 20 - 13 WAS | -2.5 | -4.5 | -7 | 4.5 | 2.5 | 43.7% | 33.6% | LA (yes) |
| NYG @ PHI | NYG 19 - 11 PHI | -1.5 | -3.0 | -8 | 6.5 | 5.0 | 46.2% | 40.7% | NYG (yes) |
| DAL @ IND | DAL 27 - 23 IND | -1.6 | -4.5 | -4 | 2.4 | 0.5 | 46.1% | 34.3% | DAL (yes) |
| DET @ MIA | DET 19 - 9 MIA | -6.4 | -6.5 | -10 | 3.6 | 3.5 | 34.5% | 27.8% | DET (yes) |
| NYJ @ KC | NYJ 12 - 35 KC | +7.2 | +9.5 | +23 | 15.8 | 13.5 | 67.3% | 80.4% | KC (yes) |
| DEN @ CAR | DEN 26 - 21 CAR | -4.6 | -3.0 | -5 | 0.4 | 2.0 | 38.6% | 41.7% | DEN (yes) |
| CLE @ NO | CLE 22 - 23 NO | +2.3 | +4.5 | +1 | 1.3 | 3.5 | 55.7% | 66.4% | NO (yes) |
| HOU @ LAC | HOU 44 - 22 LAC | -4.4 | -5.5 | -22 | 17.6 | 16.5 | 39.1% | 33.1% | HOU (yes) |
| GB @ NE | GB 45 - 27 NE | +3.5 | +3.0 | -18 | 21.5 | 21.0 | 58.6% | 62.2% | NE (no) |
| LV @ SF | LV 17 - 38 SF | +9.2 | +8.5 | +21 | 11.8 | 12.5 | 71.7% | 77.2% | SF (yes) |
| ARI @ SEA | ARI 3 - 17 SEA | +8.7 | +8.5 | +14 | 5.3 | 5.5 | 70.6% | 78.7% | SEA (yes) |
| TB @ CHI | TB 24 - 27 CHI | +7.0 | +6.5 | +3 | 4.0 | 3.5 | 67.0% | 71.4% | CHI (yes) |
| BUF @ MIN | BUF 23 - 6 MIN | -3.2 | -3.0 | -17 | 13.8 | 14.0 | 42.0% | 37.8% | BUF (yes) |

## Week 10

File first committed 2026-11-10 18:42 UTC-05:00.

| Game | Final | Model margin | Vegas line | Result | Model err | Vegas err | Model win % | Vegas win % | SU pick |
|---|---|---|---|---|---|---|---|---|---|
| WAS @ NYG | WAS 24 - 21 NYG | +1.3 | +1.5 | -3 | 4.3 | 4.5 | 53.1% | 52.6% | NYG (no) |
| NE @ DET | NE 10 - 35 DET | +3.4 | +2.5 | +25 | 21.6 | 22.5 | 58.5% | 57.2% | DET (yes) |
| JAX @ TEN | JAX 40 - 23 TEN | -11.2 | -10.5 | -17 | 5.8 | 6.5 | 24.2% | 16.8% | JAX (yes) |
| BUF @ NYJ | BUF 31 - 12 NYJ | -11.3 | -8.5 | -19 | 7.7 | 10.5 | 24.0% | 20.4% | BUF (yes) |
| MIA @ IND | MIA 22 - 24 IND | +3.1 | +4.5 | +2 | 1.1 | 2.5 | 57.7% | 66.4% | IND (yes) |
| MIN @ GB | MIN 30 - 10 GB | +5.8 | +2.5 | -20 | 25.8 | 22.5 | 64.1% | 57.2% | GB (no) |
| HOU @ CLE | HOU 24 - 27 CLE | -5.7 | -4.5 | +3 | 8.7 | 7.5 | 36.2% | 36.3% | HOU (no) |
| KC @ ATL | KC 35 - 13 ATL | -4.1 | -3.0 | -22 | 17.9 | 19.0 | 40.0% | 39.1% | KC (yes) |
| CAR @ NO | CAR 20 - 17 NO | +0.0 | +1.5 | -3 | 3.0 | 4.5 | 50.1% | 50.0% | CAR (no) |
| SEA @ LV | SEA 21 - 13 LV | -7.0 | -6.5 | -8 | 1.0 | 1.5 | 33.1% | 28.2% | SEA (yes) |
| LA @ ARI | LA 34 - 6 ARI | -6.5 | -10.0 | -28 | 21.5 | 18.0 | 34.2% | 18.8% | LA (yes) |
| SF @ DAL | SF 46 - 40 DAL | -4.3 | -3.5 | -6 | 1.7 | 2.5 | 39.5% | 35.5% | SF (yes) |
| PIT @ CIN | PIT 18 - 38 CIN | +3.5 | +4.5 | +20 | 16.5 | 15.5 | 58.6% | 65.7% | CIN (yes) |
| LAC @ BAL | LAC 23 - 20 BAL | +4.9 | +4.5 | -3 | 7.9 | 7.5 | 61.9% | 66.4% | BAL (no) |

## Week 11

File first committed 2026-11-18 18:17 UTC-05:00.

| Game | Final | Model margin | Vegas line | Result | Model err | Vegas err | Model win % | Vegas win % | SU pick |
|---|---|---|---|---|---|---|---|---|---|
| IND @ HOU | IND 3 - 26 HOU | +6.4 | +12.5 | +23 | 16.6 | 10.5 | 65.5% | 84.8% | HOU (yes) |
| PIT @ PHI | PIT 16 - 19 PHI | -4.1 | -3.5 | +3 | 7.1 | 6.5 | 39.8% | 36.4% | PIT (no) |
| MIA @ BUF | MIA 9 - 26 BUF | +13.5 | +16.5 | +17 | 3.5 | 0.5 | 80.1% | 91.1% | BUF (yes) |
| TB @ DET | TB 21 - 31 DET | +6.1 | +3.5 | +10 | 3.9 | 6.5 | 64.9% | 66.2% | DET (yes) |
| TEN @ DAL | TEN 30 - 51 DAL | +7.4 | +7.5 | +21 | 13.6 | 13.5 | 67.7% | 75.2% | DAL (yes) |
| NO @ CHI | NO 13 - 21 CHI | +10.0 | +11.5 | +8 | 2.0 | 3.5 | 73.3% | 83.7% | CHI (yes) |
| BAL @ CAR | BAL 33 - 35 CAR | +1.3 | +2.5 | +2 | 0.7 | 0.5 | 53.1% | 56.2% | CAR (yes) |
| ARI @ KC | ARI 7 - 34 KC | +11.2 | +15.5 | +27 | 15.8 | 11.5 | 75.8% | 89.9% | KC (yes) |
| NYJ @ LAC | NYJ 27 - 24 LAC | +2.4 | +3.0 | -3 | 5.4 | 6.0 | 55.9% | 61.9% | LAC (no) |
| LV @ DEN | LV 24 - 38 DEN | +9.1 | +11.5 | +14 | 4.9 | 2.5 | 71.5% | 83.3% | DEN (yes) |
| JAX @ NYG | JAX 18 - 23 NYG | -7.9 | -6.0 | +5 | 12.9 | 11.0 | 31.1% | 30.5% | JAX (no) |
| MIN @ SF | MIN 10 - 35 SF | +5.0 | +4.5 | +25 | 20.0 | 20.5 | 62.2% | 64.4% | SF (yes) |
| CIN @ WAS | CIN 20 - 22 WAS | -5.8 | -6.0 | +2 | 7.8 | 8.0 | 35.9% | 28.4% | CIN (no) |

## Week 12

File first committed 2026-11-24 19:18 UTC-05:00.

| Game | Final | Model margin | Vegas line | Result | Model err | Vegas err | Model win % | Vegas win % | SU pick |
|---|---|---|---|---|---|---|---|---|---|
| GB @ LA | GB 13 - 26 LA | +4.6 | +2.5 | +13 | 8.4 | 10.5 | 61.3% | 55.5% | LA (yes) |
| CHI @ DET | CHI 39 - 35 DET | +2.6 | -1.5 | -4 | 6.6 | 2.5 | 56.4% | 48.3% | DET (no) |
| PHI @ DAL | PHI 39 - 38 DAL | +6.7 | +8.5 | -1 | 7.7 | 9.5 | 66.2% | 78.7% | DAL (no) |
| KC @ BUF | KC 10 - 13 BUF | +3.5 | +3.0 | +3 | 0.5 | 0.0 | 58.7% | 58.5% | BUF (yes) |
| DEN @ PIT | DEN 5 - 27 PIT | -1.6 | -4.5 | +22 | 23.6 | 26.5 | 46.0% | 32.2% | DEN (no) |
| NO @ CIN | NO 9 - 19 CIN | +10.2 | +9.5 | +10 | 0.2 | 0.5 | 73.8% | 79.9% | CIN (yes) |
| ATL @ MIN | ATL 14 - 28 MIN | +6.3 | +6.5 | +14 | 7.7 | 7.5 | 65.4% | 73.0% | MIN (yes) |
| TEN @ JAX | TEN 20 - 37 JAX | +14.3 | +13.5 | +17 | 2.7 | 3.5 | 81.5% | 87.5% | JAX (yes) |
| NYG @ IND | NYG 34 - 30 IND | -2.5 | -4.5 | -4 | 1.5 | 0.5 | 43.9% | 32.9% | NYG (yes) |
| BAL @ HOU | BAL 23 - 26 HOU | +7.1 | +6.5 | +3 | 4.1 | 3.5 | 67.2% | 72.2% | HOU (yes) |
| NYJ @ MIA | NYJ 23 - 12 MIA | +1.3 | -6.5 | -11 | 12.3 | 4.5 | 53.3% | 27.8% | MIA (no) |
| NE @ LAC | NE 35 - 10 LAC | -4.6 | -3.0 | -25 | 20.4 | 22.0 | 38.6% | 38.5% | NE (yes) |
| WAS @ ARI | WAS 27 - 17 ARI | -4.0 | -6.0 | -10 | 6.0 | 4.0 | 40.2% | 27.3% | WAS (yes) |
| SEA @ SF | SEA 17 - 20 SF | +5.3 | -1.5 | +3 | 2.3 | 4.5 | 62.9% | 48.6% | SF (yes) |
| LV @ CLE | LV 16 - 13 CLE | +2.2 | +6.5 | -3 | 5.2 | 9.5 | 55.6% | 70.7% | CLE (no) |
| CAR @ TB | CAR 38 - 20 TB | +3.8 | +3.5 | -18 | 21.8 | 21.5 | 59.4% | 62.9% | TB (no) |

## Week 13

File first committed 2026-12-03 18:14 UTC-05:00.

| Game | Final | Model margin | Vegas line | Result | Model err | Vegas err | Model win % | Vegas win % | SU pick |
|---|---|---|---|---|---|---|---|---|---|
| KC @ LA | KC 17 - 10 LA | +2.1 | +1.5 | -7 | 9.1 | 8.5 | 55.3% | 52.0% | LA (no) |
| WAS @ TEN | WAS 20 - 27 TEN | -5.6 | -3.5 | +7 | 12.6 | 10.5 | 36.3% | 35.2% | WAS (no) |
| GB @ NO | GB 33 - 20 NO | -2.8 | -6.5 | -13 | 10.2 | 6.5 | 43.0% | 27.9% | GB (yes) |
| SF @ NYG | SF 33 - 23 NYG | -5.8 | -7.0 | -10 | 4.2 | 3.0 | 35.9% | 25.0% | SF (yes) |
| CIN @ CLE | CIN 10 - 27 CLE | -8.3 | -7.0 | +17 | 25.3 | 24.0 | 30.1% | 25.3% | CIN (no) |
| JAX @ CHI | JAX 9 - 27 CHI | -0.1 | +3.0 | +18 | 18.1 | 15.0 | 49.7% | 60.8% | JAX (no) |
| DET @ ATL | DET 20 - 12 ATL | -8.2 | -6.5 | -8 | 0.2 | 1.5 | 30.4% | 26.9% | DET (yes) |
| LAC @ TB | LAC 12 - 20 TB | +5.7 | +6.0 | +8 | 2.3 | 2.0 | 63.9% | 71.1% | TB (yes) |
| PHI @ ARI | PHI 38 - 39 ARI | -2.3 | -3.5 | +1 | 3.3 | 4.5 | 44.3% | 35.0% | PHI (no) |
| MIA @ DEN | MIA 10 - 41 DEN | +8.9 | +16.5 | +31 | 22.1 | 14.5 | 71.2% | 91.4% | DEN (yes) |
| BUF @ NE | BUF 24 - 26 NE | -4.1 | -8.5 | +2 | 6.1 | 10.5 | 40.0% | 21.0% | BUF (no) |
| CAR @ MIN | CAR 17 - 30 MIN | +3.5 | +6.5 | +13 | 9.5 | 6.5 | 58.6% | 71.7% | MIN (yes) |
| HOU @ PIT | HOU 10 - 13 PIT | +1.3 | -2.5 | +3 | 1.7 | 5.5 | 53.2% | 45.7% | PIT (yes) |
| DAL @ SEA | DAL 10 - 36 SEA | +3.7 | +5.5 | +26 | 22.3 | 20.5 | 59.1% | 68.5% | SEA (yes) |

## Week 14

File first committed 2026-12-10 06:55 UTC-05:00.

| Game | Final | Model margin | Vegas line | Result | Model err | Vegas err | Model win % | Vegas win % | SU pick |
|---|---|---|---|---|---|---|---|---|---|
| MIN @ NE | MIN 10 - 9 NE | +1.2 | -4.5 | -1 | 2.2 | 3.5 | 52.9% | 32.6% | NE (no) |
| IND @ PHI | IND 27 - 0 PHI | +1.4 | +3.0 | -27 | 28.4 | 30.0 | 53.5% | 58.6% | PHI (no) |
| HOU @ WAS | HOU 19 - 22 WAS | -3.0 | -3.0 | +3 | 6.0 | 6.0 | 42.6% | 40.5% | HOU (no) |
| DEN @ NYJ | DEN 24 - 22 NYJ | -5.5 | -3.0 | -2 | 3.5 | 1.0 | 36.7% | 37.7% | DEN (yes) |
| TEN @ DET | TEN 24 - 31 DET | +11.7 | +9.5 | +7 | 4.7 | 2.5 | 76.7% | 80.9% | DET (yes) |
| ATL @ CLE | ATL 13 - 27 CLE | +3.9 | +3.5 | +14 | 10.1 | 10.5 | 59.5% | 62.7% | CLE (yes) |
| CHI @ MIA | CHI 29 - 23 MIA | -12.1 | -16.5 | -6 | 6.1 | 10.5 | 22.5% | 9.6% | CHI (yes) |
| KC @ CIN | KC 20 - 30 CIN | -1.9 | -2.5 | +10 | 11.9 | 12.5 | 45.3% | 45.5% | KC (no) |
| NO @ CAR | NO 35 - 52 CAR | +4.9 | +6.0 | +17 | 12.1 | 11.0 | 62.1% | 70.8% | CAR (yes) |
| TB @ BAL | TB 33 - 32 BAL | +0.4 | +2.5 | -1 | 1.4 | 3.5 | 50.9% | 55.1% | BAL (no) |
| LAC @ LV | LAC 41 - 18 LV | +3.9 | +3.0 | -23 | 26.9 | 26.0 | 59.5% | 59.8% | LV (no) |
| LA @ SF | LA 12 - 27 SF | +5.1 | +4.5 | +15 | 9.9 | 10.5 | 62.5% | 68.0% | SF (yes) |
| NYG @ SEA | NYG 10 - 38 SEA | +7.3 | +9.5 | +28 | 20.7 | 18.5 | 67.5% | 79.2% | SEA (yes) |
| BUF @ GB | BUF 40 - 37 GB | -3.9 | -2.5 | -3 | 0.9 | 0.5 | 40.4% | 42.2% | BUF (yes) |
| PIT @ JAX | PIT 9 - 27 JAX | +2.9 | +5.5 | +18 | 15.1 | 12.5 | 57.2% | 69.1% | JAX (yes) |

## Week 15

File first committed 2026-12-16 20:49 UTC-05:00.

| Game | Final | Model margin | Vegas line | Result | Model err | Vegas err | Model win % | Vegas win % | SU pick |
|---|---|---|---|---|---|---|---|---|---|
| SF @ LAC | SF 31 - 21 LAC | -12.0 | -9.5 | -10 | 2.0 | 0.5 | 22.7% | 19.3% | SF (yes) |
| SEA @ PHI | SEA 25 - 17 PHI | -11.0 | -11.5 | -8 | 3.0 | 3.5 | 24.6% | 15.5% | SEA (yes) |
| CHI @ BUF | CHI 28 - 34 BUF | +2.5 | +3.0 | +6 | 3.5 | 3.0 | 56.1% | 61.5% | BUF (yes) |
| ATL @ WAS | ATL 22 - 21 WAS | +5.0 | +5.5 | -1 | 6.0 | 6.5 | 62.3% | 71.5% | WAS (no) |
| IND @ TEN | IND 14 - 20 TEN | -1.8 | +1.5 | +6 | 7.8 | 4.5 | 45.5% | 54.3% | IND (no) |
| BAL @ PIT | BAL 13 - 13 PIT | +5.1 | +2.5 | +0 | 5.1 | 2.5 | 62.6% | 56.3% | PIT (no) |
| CLE @ NYG | CLE 13 - 21 NYG | +0.9 | +2.5 | +8 | 7.1 | 5.5 | 52.3% | 55.5% | NYG (yes) |
| JAX @ HOU | JAX 16 - 10 HOU | -2.4 | +3.5 | -6 | 3.6 | 9.5 | 44.0% | 64.4% | JAX (yes) |
| MIA @ GB | MIA 7 - 28 GB | +9.4 | +13.5 | +21 | 11.6 | 7.5 | 72.1% | 87.5% | GB (yes) |
| CIN @ CAR | CIN 20 - 45 CAR | -2.5 | -3.5 | +25 | 27.5 | 28.5 | 43.8% | 36.4% | CIN (no) |
| NO @ TB | NO 32 - 20 TB | +5.5 | +6.5 | -12 | 17.5 | 18.5 | 63.4% | 72.2% | TB (no) |
| NYJ @ ARI | NYJ 35 - 14 ARI | -0.7 | -4.5 | -21 | 20.3 | 16.5 | 48.4% | 33.9% | NYJ (yes) |
| DEN @ LV | DEN 31 - 30 LV | -6.9 | -6.5 | -1 | 5.9 | 5.5 | 33.4% | 29.1% | DEN (yes) |
| DAL @ LA | DAL 23 - 30 LA | +4.8 | +4.5 | +7 | 2.2 | 2.5 | 61.9% | 66.2% | LA (yes) |
| DET @ MIN | DET 27 - 24 MIN | -0.8 | +3.5 | -3 | 2.2 | 6.5 | 48.1% | 63.5% | DET (yes) |
| NE @ KC | NE 23 - 20 KC | +5.1 | +10.5 | -3 | 8.1 | 13.5 | 62.6% | 83.1% | KC (no) |

## Week 16

File first committed 2026-12-24 11:12 UTC-05:00.

| Game | Final | Model margin | Vegas line | Result | Model err | Vegas err | Model win % | Vegas win % | SU pick |
|---|---|---|---|---|---|---|---|---|---|
| HOU @ PHI | HOU 17 - 13 PHI | -5.2 | -6.5 | -4 | 1.2 | 2.5 | 37.3% | 28.7% | HOU (yes) |
| GB @ CHI | GB 19 - 21 CHI | +4.1 | +3.5 | +2 | 2.1 | 1.5 | 60.0% | 62.1% | CHI (yes) |
| BUF @ DEN | BUF 24 - 20 DEN | -4.2 | -3.0 | -4 | 0.2 | 1.0 | 39.5% | 39.4% | BUF (yes) |
| LA @ SEA | LA 13 - 20 SEA | +4.4 | +3.5 | +7 | 2.6 | 3.5 | 60.7% | 64.6% | SEA (yes) |
| CIN @ IND | CIN 41 - 23 IND | -3.3 | -9.5 | -18 | 14.7 | 8.5 | 41.7% | 20.7% | CIN (yes) |
| WAS @ MIN | WAS 17 - 10 MIN | +5.0 | +7.0 | -7 | 12.0 | 14.0 | 62.2% | 72.5% | MIN (no) |
| CAR @ PIT | CAR 16 - 6 PIT | -0.5 | -3.0 | -10 | 9.5 | 7.0 | 48.8% | 38.7% | CAR (yes) |
| NE @ NYJ | NE 0 - 34 NYJ | -2.9 | +2.5 | +34 | 36.9 | 31.5 | 42.8% | 54.1% | NE (no) |
| LAC @ MIA | LAC 22 - 20 MIA | -1.9 | -4.5 | -2 | 0.1 | 2.5 | 45.3% | 33.5% | LAC (yes) |
| CLE @ BAL | CLE 20 - 23 BAL | +1.6 | +3.0 | +3 | 1.4 | 0.0 | 53.9% | 57.9% | BAL (yes) |
| TB @ ATL | TB 26 - 9 ATL | +0.0 | -3.0 | -17 | 17.0 | 14.0 | 50.0% | 38.7% | TB (no) |
| ARI @ NO | ARI 16 - 41 NO | +4.9 | +7.5 | +25 | 20.1 | 17.5 | 62.0% | 75.5% | NO (yes) |
| TEN @ LV | TEN 10 - 16 LV | -0.0 | +2.5 | +6 | 6.0 | 3.5 | 49.9% | 56.3% | TEN (no) |
| SF @ KC | SF 9 - 20 KC | -3.6 | -1.5 | +11 | 14.6 | 12.5 | 41.1% | 47.1% | SF (no) |
| JAX @ DAL | JAX 30 - 24 DAL | -4.7 | -3.0 | -6 | 1.3 | 3.0 | 38.3% | 40.4% | JAX (yes) |
| NYG @ DET | NYG 10 - 17 DET | +7.0 | +7.0 | +7 | 0.0 | 0.0 | 67.0% | 75.2% | DET (yes) |

Margins, lines, and win % are all from the home team's side, so +3.0 means the home team by 3.
