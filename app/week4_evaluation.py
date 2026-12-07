from decimal import Decimal

def evaluate_reserved(reference, actual):
    tp=len(set(reference['requirement_ids']) & set(actual['requirement_ids']))
    precision=tp/max(len(actual['requirement_ids']),1)
    recall=tp/max(len(reference['requirement_ids']),1)
    comp_total=len(reference['compliance'])
    comp_match=sum(1 for k,v in reference['compliance'].items() if actual['compliance'].get(k)==v)
    unsupported=sum(1 for x in actual.get('mandatory_met_without_evidence',[]) if x)
    commercial_ok=all(Decimal(str(actual['commercial_totals'][k]))==Decimal(str(v)) for k,v in reference['commercial_totals'].items())
    return {'requirement_precision':round(precision*100,1),'requirement_recall':round(recall*100,1),'compliance_agreement':round(comp_match/max(comp_total,1)*100,1),'unsupported_mandatory_met':unsupported,'commercial_totals_match':commercial_ok}
