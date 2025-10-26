from typing import List, Optional, TypedDict

from ..common.types import Metadata


class Hit(TypedDict, total=False):
    pass


def search(query: str, filters: Optional[Metadata] = None) -> List[Hit]:
    pass
