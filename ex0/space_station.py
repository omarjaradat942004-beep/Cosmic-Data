from datetime import datetime

try:
    from pydantic import BaseModel, Field

except ImportError:
    print("please install pydantic")
    print("use the command: pip install pydantic")


class SpaceStation(BaseModel):

    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=0, le=20)
    power_level: float = Field(ge=0, le=100)
    oxygen_level: float = Field(ge=0, le=100)
    last_maintenance: datetime = Field()
    is_operational: bool = Field(default=True)
    notes: str | None = Field(max_length=200)

    def display(self) -> str:

        return (
            f"ID: {self.station_id}\n"
            f"Name: {self.name}\n"
            f"Crew: {self.crew_size} people\n"
            f"Power: {self.power_level}%\n"
            f"Oxygen: {self.oxygen_level}%\n"
            f"Status: {self.notes}"
        )


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")
    print("Valid station created:")
    space_station1 = SpaceStation(
        station_id="SS001",
        name="International Space Station",
        crew_size=6,
        power_level=85.5,
        oxygen_level=92.3,
        last_maintenance=datetime.now(),
        notes="Operational"
    )
    print(space_station1.display())
    print("========================================")
    space_station2 = SpaceStation(
            station_id="SS001",
            name="International Space Station",
            crew_size=21,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=datetime.now(),
            notes="Operational"
        )


if (__name__ == "__main__"):
    main()
