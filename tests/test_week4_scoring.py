from decimal import Decimal
from app.ranking_engine import rank_bidders

def test_tie_handling():
    rows=[
      {'bidder_id':'B1','score':'90.00','comparable_price':'100','eligibility':{'eligible':True,'recommendation_blocked':False}},
      {'bidder_id':'B2','score':'90.00','comparable_price':'100','eligibility':{'eligible':True,'recommendation_blocked':False}},
    ]
    out=rank_bidders(rows)
    assert out[0]['rank']==1 and out[1]['rank']==1

def test_price_tiebreak():
    rows=[
      {'bidder_id':'B1','score':'90.00','comparable_price':'100','eligibility':{'eligible':True,'recommendation_blocked':False}},
      {'bidder_id':'B2','score':'90.00','comparable_price':'110','eligibility':{'eligible':True,'recommendation_blocked':False}},
    ]
    out=rank_bidders(rows)
    assert out[0]['bidder_id']=='B1'
