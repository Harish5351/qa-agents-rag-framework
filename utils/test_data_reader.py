"""Reads testdata/<module>.json. The key is the exact scenario title."""

import json
from dataclasses import dataclass

from support.config import TESTDATA_DIR


@dataclass(frozen=True)
class Product:
    name: str
    price: str


class ScenarioData:
    """Test data of one scenario. A missing key a step needs is a clear error."""

    def __init__(self, module: str, scenario_name: str, values: dict[str, object]):
        self._where = f"testdata/{module}.json, scenario '{scenario_name}'"
        self._values = values

    def text(self, key: str):
        value = self._get(key)
        if not isinstance(value, str):
            raise TypeError(f"'{key}' must be a text in {self._where}.")
        return value

    def number(self, key: str):
        value = self._get(key)
        if not isinstance(value, int):
            raise TypeError(f"'{key}' must be a number in {self._where}.")
        return value

    def texts(self, key: str):
        value = self._get(key)
        if not isinstance(value, list):
            raise TypeError(f"'{key}' must be a list in {self._where}.")
        return [str(item) for item in value]

    def fields(self, key: str):
        value = self._get(key)
        if not isinstance(value, dict):
            raise TypeError(f"'{key}' must be an object in {self._where}.")
        return {str(name): str(item) for name, item in value.items()}

    def products(self, key: str):
        """A list of {"name": ..., "price": ...}."""
        value = self._get(key)
        if not isinstance(value, list):
            raise TypeError(f"'{key}' must be a list in {self._where}.")
        return [Product(str(item["name"]), str(item["price"])) for item in value]

    def _get(self, key: str):
        if key not in self._values:
            raise KeyError(f"'{key}' is missing in {self._where}.")
        return self._values[key]


def get_scenario_data(module: str, scenario_name: str):
    path = TESTDATA_DIR / f"{module}.json"
    if not path.is_file():
        raise FileNotFoundError(f"No test data file for module '{module}': {path}")
    content: dict[str, dict[str, object]] = json.loads(path.read_text(encoding="utf-8"))
    return ScenarioData(module, scenario_name, content.get(scenario_name, {}))
