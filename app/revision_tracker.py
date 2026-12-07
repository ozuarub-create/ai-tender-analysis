def revisions_for(documents):
    return [{'document_id':d['document_id'],'revision':d.get('revision','R0'),'supersedes':d.get('supersedes')} for d in documents]
