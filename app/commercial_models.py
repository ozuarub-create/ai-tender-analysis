from dataclasses import dataclass, asdict
from decimal import Decimal
from typing import Optional

@dataclass
class CommercialLine:
    tender_line_id: str
    bidder: str
    original_description: str
    mapped_description: str
    quoted_qty: Optional[Decimal]
    quoted_unit: str
    quoted_rate: Optional[Decimal]
    quoted_amount: Optional[Decimal]
    currency: str
    source_sheet: str
    source_cell: str
    mapping_status: str
    confidence: Decimal
    alternative_offer: bool = False
    excluded: bool = False
    arithmetic_error: bool = False

    def to_dict(self):
        d = asdict(self)
        for k, v in list(d.items()):
            if isinstance(v, Decimal): d[k] = str(v)
        return d
