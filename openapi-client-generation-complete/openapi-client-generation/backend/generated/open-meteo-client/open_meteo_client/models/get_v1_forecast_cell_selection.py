from enum import Enum


class GetV1ForecastCellSelection(str, Enum):
    LAND = "land"
    NEAREST = "nearest"
    SEA = "sea"

    def __str__(self) -> str:
        return str(self.value)
