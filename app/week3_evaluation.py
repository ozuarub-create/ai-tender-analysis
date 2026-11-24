from collections import Counter

def mapping_accuracy(rows):
    correct=sum(1 for r in rows if r['predicted_label']==r['reference_label'])
    return correct/len(rows) if rows else 0

def evaluation_summary(rows, fixtures):
    return {
      'mapping_accuracy':mapping_accuracy(rows),
      'mapping_correct':sum(r['predicted_label']==r['reference_label'] for r in rows),
      'mapping_total':len(rows),
      'fixture_passed':sum(bool(f['pass']) for f in fixtures),
      'fixture_total':len(fixtures),
      'labels':dict(Counter(r['reference_label'] for r in rows)),
    }
