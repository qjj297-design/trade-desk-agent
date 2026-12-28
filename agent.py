"""Trade Desk Agent: landed-cost quote engine for foreign-trade desks.
Built for Fly Hack-mas on Fly.io Sprites. Demo: https://trade-desk-agent-calqn.sprites.app
"""
from dataclasses import dataclass


@dataclass
class Quote:
    product: str
    quantity: int
    unit_cost_usd: float
    freight_usd: float
    duty_rate: float
    margin_rate: float
    moq: int = 0

    def landed_unit_cost(self):
        goods = self.quantity * self.unit_cost_usd
        return (goods + self.freight_usd) * (1 + self.duty_rate) / self.quantity

    def unit_price(self):
        return self.landed_unit_cost() / (1 - self.margin_rate)

    def summary(self):
        return {
            "product": self.product,
            "quantity": self.quantity,
            "moq_ok": self.quantity >= self.moq,
            "landed_unit_cost_usd": round(self.landed_unit_cost(), 3),
            "unit_price_usd": round(self.unit_price(), 3),
            "order_total_usd": round(self.unit_price() * self.quantity, 2),
        }


if __name__ == "__main__":
    demo = Quote("USB-C fast charger", 5000, 2.40, 1800, 0.05, 0.25, moq=3000)
    print(demo.summary())
