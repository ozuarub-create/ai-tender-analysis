from difflib import SequenceMatcher

def normalize(s):
    return ' '.join(''.join(ch.lower() if ch.isalnum() else ' ' for ch in s).split())

def mapping_score(a,b):
    return SequenceMatcher(None, normalize(a), normalize(b)).ratio()

def map_line(description, tender_lines):
    scored = sorted(((mapping_score(description,t['description']), t) for t in tender_lines), key=lambda x:x[0], reverse=True)
    score, best = scored[0]
    if score < 0.45:
        return {'tender_line_id': None, 'status':'unsupported', 'confidence': round(score,3)}
    return {'tender_line_id':best['id'], 'status':'uncertain' if score < 0.72 else 'mapped', 'confidence':round(score,3)}
