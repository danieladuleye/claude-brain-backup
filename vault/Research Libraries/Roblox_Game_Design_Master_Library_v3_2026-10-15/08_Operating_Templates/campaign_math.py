#!/usr/bin/env python3
"""Small, standard-library-only marketing math helper for *hypothetical or measured* Roblox game campaigns.

Usage:
  python campaign_math.py
  python campaign_math.py path/to/campaign.json

Do not treat the example numbers as Roblox benchmarks. Monetary input MUST use
consistent units; e.g., USD campaign cost and USD net developer contribution.
"""
import json
import pathlib
import sys

SAMPLE = {
    "campaign": "Example only: creator outreach/Ads Manager test",
    "monetary_unit": "USD",
    "ad_spend": 50,
    "impressions": 20000,
    "clicks": 1000,
    "attributed_plays": 600,
    "paid_new_unique_players": 520,
    "activated_new_players": 210,
    "d1_returned_from_new_cohort": 78,
    "d7_returned_from_new_cohort": 25,
    "observed_day30_net_developer_contribution": 22.0
}

def ratio(n, d):
    return round(n / d, 4) if d else None

def calculate(c):
    spend = c['ad_spend']; impressions=c['impressions']; clicks=c['clicks']
    plays=c['attributed_plays']; unique=c['paid_new_unique_players']
    activated=c['activated_new_players']; d1=c['d1_returned_from_new_cohort']
    d7=c['d7_returned_from_new_cohort']; value=c['observed_day30_net_developer_contribution']
    amounts=(spend,impressions,clicks,plays,unique,activated,d1,d7,value)
    if any(not isinstance(i,(int,float)) or i < 0 for i in amounts):
        raise ValueError('All numbers must be nonnegative numeric values.')
    if unique > plays or activated > unique or d1 > unique or d7 > unique or clicks > impressions:
        raise ValueError('Inconsistent counts: unique ≤ attributed plays; activated and returns ≤ unique; clicks ≤ impressions.')
    result={
      'campaign':c.get('campaign',''),
      'currency_or_unit':c.get('monetary_unit','same units required'),
      'CTR_click_per_impression':ratio(clicks,impressions),
      'click_to_play':ratio(plays,clicks),
      'CPP_spend_per_attributed_play':ratio(spend,plays),
      'CAC_spend_per_new_unique':ratio(spend,unique),
      'activation_rate_new_cohort':ratio(activated,unique),
      'cost_per_activated_new_player':ratio(spend,activated),
      'D1_new_cohort_return':ratio(d1,unique),
      'D7_new_cohort_return':ratio(d7,unique),
      'D30_observed_contribution_per_new_player':ratio(value,unique),
      'day30_observed_ROAS':ratio(value,spend),
      'net_before_other_costs':round(value-spend,2),
      'warning':'Illustrative mechanics. Confirm same money units, unique players and attribution windows; not causal inference or projected LTV.'
    }
    return result

if __name__=='__main__':
    obj = SAMPLE if len(sys.argv)<2 else json.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8'))
    print(json.dumps(calculate(obj),indent=2))
