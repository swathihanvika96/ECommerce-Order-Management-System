from typing import Optional

from fastapi import Query


class ProductFilter:

    def __init__(

        self,

        category: Optional[str] = Query(None),

        min_price: Optional[float] = Query(None),

        max_price: Optional[float] = Query(None),

        is_active: Optional[bool] = Query(True)

    ):

        self.category = category

        self.min_price = min_price

        self.max_price = max_price

        self.is_active = is_active