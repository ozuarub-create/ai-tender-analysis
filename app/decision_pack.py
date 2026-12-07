def build_decision_pack_payload(workspace, assumptions, scoring_config, revisions, run_id):
    return {'run_id':run_id,'workspace':workspace,'assumptions':assumptions,'scoring_config':scoring_config,'revisions':revisions}
