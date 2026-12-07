from decimal import Decimal
from .scoring_engine import weighted_score

def compare_scenarios(bidder_scores, scenarios):
    out=[]
    for name,weights in scenarios.items():
        scenario=[]
        for bidder,criteria in bidder_scores.items():
            scenario.append({'bidder_id':bidder,'score':str(weighted_score(criteria,weights))})
        scenario.sort(key=lambda x:(-Decimal(x['score']),x['bidder_id']))
        out.append({'scenario':name,'ranking':[x['bidder_id'] for x in scenario],'scores':scenario})
    return out
