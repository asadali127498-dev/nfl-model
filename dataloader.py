import nfl_data_py as nfl
import pandas as pd

# nfl_data_py's import_schedules reads habitatring.com/games.csv, which started
# 404ing on 2026-12-03. It's the same file nflverse keeps on GitHub, so I read
# that copy directly instead. Same columns, same rows, nothing about the model changes.
SCHEDULES_URL = 'https://raw.githubusercontent.com/nflverse/nfldata/master/data/games.csv'

def load_schedules(years):
    df = pd.read_csv(SCHEDULES_URL)
    df = df[df['season'].isin(years)]
    df = df[df['game_type'] == 'REG']
    df = df.sort_values('gameday')
    return df

def load_pbp(years):
    pbp = nfl.import_pbp_data(years)
    pbp = pbp[pbp['posteam'].notna()]
    return pbp

def load_injuries(years):
    return nfl.import_injuries(years)

def load_snap_counts(years):
    return nfl.import_snap_counts(years)

def load_ids():
    return nfl.import_ids()

def load_ngs_passing(years):
    return nfl.import_ngs_data(stat_type='passing', years=years)

def load_ftn(years):
    return nfl.import_ftn_data(years=years)

