"""Everything that belongs to one scenario. Created before it, discarded after it."""

from dataclasses import dataclass, field

from utils.test_data_reader import Product, ScenarioData


@dataclass
class ScenarioContext:
    scenario_name: str
    scenario_data: ScenarioData
    username: str = ""
    alerts: list[str] = field(default_factory=list)
    noted_slide: str = ""
    listed_products: dict[str, list[str]] = field(default_factory=dict)
    opened_products: list[Product] = field(default_factory=list)
    incomplete_products: list[str] = field(default_factory=list)

    @property
    def last_alert(self):
        return self.alerts[-1] if self.alerts else ""
