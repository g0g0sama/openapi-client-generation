from enum import Enum


class GetV1ForecastTimeformat(str, Enum):
    ISO8601 = "iso8601"
    UNIXTIME = "unixtime"

    def __str__(self) -> str:
        return str(self.value)
