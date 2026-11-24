from collections import defaultdict

def summarize(rows):
    totals=defaultdict(lambda:{'quoted_total':0.0,'normalized_total':0.0,'comparable':True,'issues':0})
    for r in rows:
        b=totals[r['bidder']]
        if r.get('quoted_amount') is not None: b['quoted_total'] += float(r['quoted_amount'])
        if r.get('normalized_amount') is not None: b['normalized_total'] += float(r['normalized_amount'])
        else: b['comparable']=False; b['issues']+=1
    return dict(totals)
