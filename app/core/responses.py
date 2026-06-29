from typing import Any, Generic, List, Optional, TypeVar

from pydantic import BaseModel
from pydantic.generics import GenericModel

T = TypeVar("T")


class SuccessResponse(GenericModel, Generic[T]):
    """
    Generic Success Response
    """

    success: bool = True
    message: str
    data: Optional[T] = None


class ErrorResponse(BaseModel):
    """
    Generic Error Response
    """

    success: bool = False
    message: str


class PaginationResponse(GenericModel, Generic[T]):
    """
    Generic Pagination Response
    """

    success: bool = True
    total_records: int
    current_page: int
    limit: int
    data: List[T]