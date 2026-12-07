from .scoring_engine import weighted_score
from .eligibility_engine import assess_eligibility
from .ranking_engine import rank_bidders

def build_workspace(requirements, compliance, commercial, scoring_config):
    bidders=sorted({x['bidder_id'] for x in compliance})
    rows=[]
    for bidder in bidders:
        comp=[x for x in compliance if x['bidder_id']==bidder]
        mandatory_failure=any(x.get('mandatory') and x['status']=='not met' for x in comp)
        unresolved=any(x.get('mandatory') and x['status']=='not evidenced' for x in comp)
        c=commercial[bidder]
        elig=assess_eligibility(mandatory_failure=mandatory_failure, unresolved_mandatory=unresolved, incomplete_comparable_price=not c.get('comparable_complete',False))
        score=weighted_score(scoring_config['criteria_scores'][bidder], scoring_config['weights'])
        rows.append({'bidder_id':bidder,'eligibility':elig,'score':str(score),'comparable_price':c.get('comparable_total')})
    return {'requirements':requirements,'compliance':compliance,'commercial':commercial,'rankings':rank_bidders(rows)}
