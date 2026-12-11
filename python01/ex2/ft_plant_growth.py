class Plant:
    name: str
    height: float
    days: int
    growth_rate: float

    def show(self) -> None:
        height = round(self.height, 1)
        print(f"{self.name}: {height}cm, {self.days} days old")

    def grow(self) -> None:
        self.height = self.height + self.growth_rate

    def age(self) -> None:
        self.days = self.days + 1


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")

    rose = Plant()
    rose.name = "Rose"
    rose.height = 25.0
    rose.days = 30
    rose.growth_rate = 0.8

    start_height = rose.height
    rose.show()

    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.grow()
        rose.age()
        rose.show()

    growth = round(rose.height - start_height, 1)
    print(f"Growth this week: {growth}cm")
