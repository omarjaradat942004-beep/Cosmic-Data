from datetime import datetime
from enum import Enum
from typing import Self, Any
from sys import exit

try:
    from pydantic import BaseModel, Field, ValidationError, model_validator

except ImportError:
    print("please install pydantic")
    print("use the command: pip install pydantic")
    exit(1)


class Rank(Enum):
    """ creates enum variables"""
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    """iner module"""

    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank = Field()
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    """outer module"""

    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime = Field(default_factory=datetime.now)
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def Validate_mission_id(self) -> Self:
        if (not self.mission_id.startswith('M')):
            raise ValueError("mission_id must start with 'M'")
        return (self)

    @model_validator(mode="after")
    def Validate_crew(self) -> Self:
        has_rank: bool = False
        for member in self.crew:
            if (member.rank in (Rank.COMMANDER, Rank.CAPTAIN)):
                has_rank = True
        if (not has_rank):
            raise ValueError("Must have at least one Commander or Captain")
        return (self)

    @model_validator(mode="after")
    def Validate_experience(self) -> Self:
        if (self.duration_days > 365):
            exper_memb: int = 0
            for exper in self.crew:
                if (exper.years_experience >= 5):
                    exper_memb += 1

            if (exper_memb * 2 < len(self.crew)):
                raise ValueError("Long missions (> 365 days) need 50"
                                 "precent experienced crew (5+ years)")
        return (self)

    @model_validator(mode="after")
    def Validate_is_active(self) -> Self:
        for crew in self.crew:
            if (not crew.is_active):
                raise ValueError("All crew members must be active")
        return (self)

    def display(self) -> None:
        """Returns The Fields and display them"""
        print(f"Mission: {self.mission_name}")
        print(f"ID: {self.mission_id}")
        print(f"Destination: {self.destination}")
        print(f"Duration: {self.duration_days} days")
        print(f"Budget: ${self.budget_millions}M")
        print(f"Crew size: {len(self.crew)}")
        print("Crew members:")
        for member in self.crew:
            print(f"- {member.name} ({member.rank.value})"
                  f"- {member.specialization}")


def main() -> None:

    print("Space Mission Crew Validation")
    print("=========================================")
    print("Valid mission created:")
    sarah = CrewMember(
        member_id="CM001", name="Sarah Connor",
        rank=Rank.COMMANDER, age=45,
        specialization="Mission Command", years_experience=20
        )
    john = CrewMember(
        member_id="CM002", name="John Smith",
        rank=Rank.LIEUTENANT, age=35,
        specialization="Navigation", years_experience=8
        )
    alice = CrewMember(
        member_id="CM003", name="Alice Johnson",
        rank=Rank.OFFICER, age=28,
        specialization="Engineering", years_experience=3
        )

    data: dict[str, Any] = dict(
        mission_id="M2024_MARS",
        mission_name="Mars Colony Establishment",
        destination="Mars", duration_days=900,
        budget_millions=2500.0
            )

    mission = SpaceMission(**data, crew=[sarah, john, alice])
    mission.display()

    print("=========================================")
    try:
        SpaceMission(**data, crew=[john, alice])
    except ValidationError as e:
        print("Expected validation error:")
        print(e)


if (__name__ == "__main__"):
    main()
