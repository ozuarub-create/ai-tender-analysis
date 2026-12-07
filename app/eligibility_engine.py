def assess_eligibility(*, mandatory_failure=False, unresolved_mandatory=False, incomplete_comparable_price=False):
    if mandatory_failure:
        return {'eligible': False, 'recommendation_blocked': True, 'reason': 'mandatory_failure'}
    if unresolved_mandatory:
        return {'eligible': None, 'recommendation_blocked': True, 'reason': 'unresolved_mandatory_evidence'}
    if incomplete_comparable_price:
        return {'eligible': True, 'recommendation_blocked': True, 'reason': 'incomplete_comparable_price'}
    return {'eligible': True, 'recommendation_blocked': False, 'reason': 'eligible'}
