from decimal import Decimal

def rank_bidders(rows):
    eligible=[r for r in rows if r['eligibility'].get('eligible') is True and not r['eligibility'].get('recommendation_blocked')]
    blocked=[r for r in rows if r not in eligible]
    eligible=sorted(eligible, key=lambda r:(-Decimal(str(r['score'])), Decimal(str(r['comparable_price'])) if r.get('comparable_price') is not None else Decimal('Infinity'), r['bidder_id']))
    rank=0; prev=None
    for i,r in enumerate(eligible, start=1):
        key=(Decimal(str(r['score'])), Decimal(str(r['comparable_price'])))
        if key!=prev: rank=i
        r['rank']=rank; prev=key
    for r in blocked: r['rank']=None
    return eligible+blocked
