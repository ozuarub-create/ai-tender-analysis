import hashlib, json, datetime

def create_run_id(payload):
    canon=json.dumps(payload,sort_keys=True,separators=(',',':')).encode()
    stamp=datetime.datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')
    return f"RUN-{stamp}-{hashlib.sha256(canon).hexdigest()[:8]}"

def snapshot_run(run_id, inputs, config, outputs):
    return {'run_id':run_id,'inputs':inputs,'config':config,'outputs':outputs}
