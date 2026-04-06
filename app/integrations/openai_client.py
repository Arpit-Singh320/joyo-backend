from typing import Any

from api_joyo_core import plant_health, plant_recognition


class OpenAIClientAdapter:
    def get_plant_recognition(self) -> Any:
        return plant_recognition

    def get_plant_health(self) -> Any:
        return plant_health
