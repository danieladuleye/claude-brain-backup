#!/usr/bin/env python3
"""Reproducible fictional game economy simulation: CLI, zero third-party dependencies.

Usage: python economy_simulator.py example_economy_config.json out/
IMPORTANT: Simulates upgrade affordability and currency flows under assumed behavior.
DOES NOT predict real retention, dopamine, revenues or a game's chance of success.
"""
import csv
import json
import math
import random
import statistics
import sys
from collections import defaultdict
from pathlib import Path


def quantile(values, p):
    values = sorted(values)
    if not values:
        return None
    i = (len(values)-1) * p
    lo, hi = math.floor(i), math.ceil(i)
    return values[lo] + (values[hi] - values[lo]) * (i - lo)


def rounded(v):
    return round(v, 3) if v is not None else ''


def simulate(cfg, multiplier=1.0):
    rng = random.Random(cfg['seed'])
    allplayers = []
    dayrows = []
    for profile, p in cfg['profiles'].items():
        for _ in range(p['count']):
            allplayers.append(dict(profile=profile, wallet=cfg['starting_wallet'], level=0,
                                   mint=cfg['starting_wallet'], sink=0, active_seconds=0,
                                   first_upgrade_active_min=None, milestone_min={}, loops=0,
                                   succeeded=0, sampled_days=0))
    for day in range(1, cfg['days']+1):
        for player in allplayers:
            spec=cfg['profiles'][player['profile']]
            # Activity is a modeling assumption; the simulator cannot estimate actual retention.
            if rng.random() > spec['days_played_fraction']:
                continue
            player['sampled_days']+=1
            offline = min(cfg['offline_reward_cap'], cfg['offline_coins_per_upgrade_per_day']*player['level'])
            player['wallet'] += offline
            player['mint'] += offline
            base_minutes = spec['daily_minutes']
            minutes = max(0, base_minutes * (1 + rng.uniform(-1, 1)*spec['daily_minutes_variation']))
            opportunities = int((minutes*60) / cfg['loop_seconds'])
            today_successes=0
            quest_given=False
            for _ in range(opportunities):
                player['loops'] += 1
                player['active_seconds'] += cfg['loop_seconds']
                success = rng.random() < spec['win_probability']
                if success:
                    player['succeeded']+=1
                    today_successes+=1
                payout=(cfg['base_reward_per_success'] * multiplier *
                        cfg['upgrade_earn_growth']**player['level'] *
                        (1.0 if success else cfg['failure_reward_fraction']) *
                        rng.uniform(1-cfg['reward_variance_fraction'],
                                    1+cfg['reward_variance_fraction']))
                player['wallet']+=payout
                player['mint']+=payout
                if today_successes >= cfg['daily_quest_successes_required'] and not quest_given:
                    bonus=cfg['daily_quest_reward']
                    quest_given=True
                    player['wallet']+=bonus
                    player['mint']+=bonus
                # Assumes rational auto-buyer purchasing next level immediately. Real humans differ.
                while player['level'] < cfg['max_upgrade_level']:
                    price=cfg['upgrade_cost_initial']*cfg['upgrade_cost_growth']**player['level']
                    if player['wallet']+1e-8 < price:
                        break
                    player['wallet']-=price
                    player['sink']+=price
                    player['level']+=1
                    if player['first_upgrade_active_min'] is None:
                        player['first_upgrade_active_min']=player['active_seconds']/60
                    if player['level'] in (3, 5, 8, 10, 15):
                        player['milestone_min'][player['level']]=player['active_seconds']/60
            if player['wallet'] < -1e-7:
                raise AssertionError('negative wallet')
        for name in cfg['profiles']:
            pop=[x for x in allplayers if x['profile']==name]
            balances=[x['wallet'] for x in pop]
            dayrows.append(dict(scenario_multiplier=multiplier,day=day,profile=name,
                                n=len(pop),wallet_p10=rounded(quantile(balances,.10)),
                                wallet_p50=rounded(quantile(balances,.50)),
                                wallet_p90=rounded(quantile(balances,.90)),
                                upgrade_p50=rounded(quantile([x['level'] for x in pop],.50)),
                                minted=rounded(sum(x['mint'] for x in pop)),
                                sunk=rounded(sum(x['sink'] for x in pop)),
                                outstanding=rounded(sum(balances))))
    # Consistency check: initial money is counted as minted here only so the ledger reconciles.
    assert abs(sum(x['mint']-x['sink']-x['wallet'] for x in allplayers)) < 0.01
    summary=[]
    for name in cfg['profiles']:
        pop=[x for x in allplayers if x['profile']==name]
        row=dict(scenario_multiplier=multiplier, profile=name, players=len(pop),
                 completed_loops=sum(x['loops'] for x in pop),
                 success_fraction=rounded(sum(x['succeeded'] for x in pop) / max(1,sum(x['loops'] for x in pop))),
                 mean_active_minutes=rounded(statistics.mean(x['active_seconds']/60 for x in pop)),
                 p10_wallet=rounded(quantile([x['wallet'] for x in pop],.10)),
                 p50_wallet=rounded(quantile([x['wallet'] for x in pop],.50)),
                 p90_wallet=rounded(quantile([x['wallet'] for x in pop],.90)),
                 p50_upgrade_level=rounded(quantile([x['level'] for x in pop],.50)),
                 p10_upgrade_level=rounded(quantile([x['level'] for x in pop],.10)),
                 p90_upgrade_level=rounded(quantile([x['level'] for x in pop],.90)),
                 share_reached_upgrade1=rounded(sum(x['level']>=1 for x in pop)/len(pop)),
                 p50_first_upgrade_active_min=rounded(quantile([x['first_upgrade_active_min'] for x in pop if x['first_upgrade_active_min'] is not None],.5)),
                 minted=rounded(sum(x['mint'] for x in pop)),
                 sunk=rounded(sum(x['sink'] for x in pop)),
                 sink_coverage=rounded(sum(x['sink'] for x in pop)/max(1e-9,sum(x['mint'] for x in pop))))
        for milestone in (3,5,8,10,15):
            hits=[x['milestone_min'][milestone] for x in pop if milestone in x['milestone_min']]
            row[f'share_reached_level{milestone}']=rounded(len(hits)/len(pop))
            row[f'p50_active_minutes_to_level{milestone}_among_completers']=rounded(quantile(hits,.5))
        summary.append(row)
    return summary, dayrows


def write_rows(filename, rows):
    with filename.open('w',newline='',encoding='utf8') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    if len(sys.argv)!=3:
        raise SystemExit('Usage: python economy_simulator.py config.json output_directory')
    cfg=json.loads(Path(sys.argv[1]).read_text(encoding='utf8'))
    out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
    # Curves measure sensitivity to payout changes, NOT real behavioral adaptation.
    summaries=[]; histories=[]
    for mult in (0.8,1.0,1.5,2.0):
        s,h=simulate(cfg,multiplier=mult)
        summaries.extend(s); histories.extend(h)
    write_rows(out/'scenario_summary.csv', summaries)
    write_rows(out/'daily_wallet_curves.csv', histories)
    with (out/'methodology.txt').open('w', encoding='utf8') as f:
        f.write('Fictional seeded model. Profiles and days_played_fraction are assumptions, not measured retention.\n')
        f.write('Unmet milestones reported with reach share; median completion time excludes never reached.\n')
        f.write('Minted includes starting wallet. Sink coverage is not a universal target of 1.\n')
        f.write('Scenarios use the same seed and profile assumptions; outcomes are model sensitivity, NOT causal evidence.\n')
        f.write('Only a real player cohort and measured economy events can justify live-game changes.\n')
    print('Wrote', out/'scenario_summary.csv', 'and', out/'daily_wallet_curves.csv')
    for row in summaries:
        if row['scenario_multiplier']==1.0:
            print(row['profile'], 'p50 level:',row['p50_upgrade_level'], 'p50 wallet:',row['p50_wallet'], 'sink coverage:',row['sink_coverage'])


if __name__=='__main__':
    main()
