# Downloads the free nflverse files the advanced numbers are built from: python3 adv_files.py <folder> <season>
import json, sys, urllib.request, concurrent.futures as cf
d, y = sys.argv[1], int(sys.argv[2]); B = 'https://github.com/nflverse/nflverse-data/releases/download'
F = {f'pbp_{s}.parquet': f'pbp/play_by_play_{s}.parquet' for s in range(y - 2, y + 1)} | {f'snap_{s}.csv': f'snap_counts/snap_counts_{s}.csv' for s in range(y - 2, y + 1)} | {f'stats_player_reg_{s}.csv': f'stats_player/stats_player_reg_{s}.csv' for s in range(2018, y + 1)} | {f'ngs_{k}.csv.gz': f'nextgen_stats/ngs_{k}.csv.gz' for k in ('passing', 'receiving', 'rushing')} | {f'advstats_season_{k}.csv': f'pfr_advstats/advstats_season_{k}.csv' for k in ('pass', 'rec', 'rush')} | {'players.csv': 'players/players.csv'}
def g(x):
    for i in range(3):
        try: urllib.request.urlretrieve(f'{B}/{x[1]}', f'{d}/{x[0]}'); return
        except Exception as e: err = e
    raise SystemExit(f'{x[1]}: {err}')
with cf.ThreadPoolExecutor(4) as ex: list(ex.map(g, F.items()))
urllib.request.urlretrieve('https://api.sleeper.app/v1/players/nfl', d + '/sleeper_players.json')
