from datetime import datetime
from sys import exit
try:
    from pydantic import BaseModel, Field, ValidationError

except ImportError:
    print("please install pydantic")
    print("use the command: pip install pydantic")
    exit(1)


class SpaceStation(BaseModel):
    """SpaceStation is now a pydantic class as it inherits from BaseModel,

        __init__ and __str__ and other methods its class attributes are init,

        by BaseModel __init__ its attributes are rules are custumized by Field,

        like range, size, default value etc.
    """

    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=0, le=20)
    power_level: float = Field(ge=0, le=100)
    oxygen_level: float = Field(ge=0, le=100)
    last_maintenance: datetime = Field(default_factory=datetime.now)
    is_operational: bool = Field(default=True)
    notes: str | None = Field(default=None, max_length=200)

    def display(self) -> str:
        """Returns The Fields and display them"""

        res: str = "Operational"
        if (not self.is_operational):
            res = "Not Operational"

        return (
            f"ID: {self.station_id}\n"
            f"Name: {self.name}\n"
            f"Crew: {self.crew_size} people\n"
            f"Power: {self.power_level}%\n"
            f"Oxygen: {self.oxygen_level}%\n"
            f"Status: {res}"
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
    )
    print(space_station1.display())
    print("========================================")
    try:
        print("Expected validation error:")
        space_station2 = SpaceStation(
            station_id="SS001",
            name="International Space Station",
            crew_size=21,
            power_level=85.5,
            oxygen_level=92.3,
        )
        print(space_station2)

    except ValidationError as e:
        print(e)


if (__name__ == "__main__"):
    main()
