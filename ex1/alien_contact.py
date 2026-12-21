from datetime import datetime
from enum import Enum
from typing import Self
from sys import exit

try:
    from pydantic import BaseModel, Field, ValidationError, model_validator

except ImportError:
    print("please install pydantic")
    print("use the command: pip install pydantic")
    exit(1)


class ContactType(Enum):
    """ creates enum variables"""

    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    """ makes fields and model_validator
        to check the validated Fields then
        to check the validate methods
    """

    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime = Field(default_factory=datetime.now)
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType = Field()
    signal_strength: float = Field(ge=0, le=10)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str | None = Field(default=None, max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode="after")
    def validate_contact_id(self) -> Self:
        if (not self.contact_id.startswith("AC")):
            raise ValueError("Contact ID must start with 'AC'")
        return (self)

    @model_validator(mode="after")
    def validate_physical_contact(self) -> Self:
        if (
            self.contact_type == ContactType.PHYSICAL
            and not self.is_verified
        ):
            raise ValueError("Physical contact must be verified")
        return (self)

    @model_validator(mode="after")
    def validate_telepathic_contact(self) -> Self:
        if (
            self.contact_type == ContactType.TELEPATHIC
            and self.witness_count < 3
        ):
            raise ValueError("Telepathic contact requires"
                             " at least 3 witnesses")
        return (self)

    @model_validator(mode="after")
    def validate_strong_signal(self) -> Self:
        if (self.signal_strength > 7.0 and not self.message_received):
            raise ValueError("Strong signals must include a received message")
        return (self)

    def display(self) -> str:
        """Returns The Fields and display them"""
        return (
                f"ID: {self.contact_id}\n"
                f"Type: {self.contact_type.value}\n"
                f"Location: {self.location} people\n"
                f"Signal: {self.signal_strength}/10\n"
                f"Duration: {self.duration_minutes} minutes\n"
                f"Witnesses: {self.witness_count}\n"
                f"Message: {self.message_received}"
            )


def main() -> None:
    print("Alien Contact Log Validation")
    print("======================================")
    alien_contact1 = AlienContact(
        contact_id="AC_2024_001",
        location="Area 51, Nevada",
        contact_type=ContactType.RADIO,
        signal_strength=8.5,
        duration_minutes=45,
        witness_count=5,
        message_received="Greetings from Zeta Reticuli",
        is_verified=True
    )

    print(alien_contact1.display())
    print("======================================")
    try:
        alien_contact2 = AlienContact(
                contact_id="AC_2024_001",
                location="Area 51, Nevada",
                contact_type=ContactType.PHYSICAL,
                signal_strength=8.5,
                duration_minutes=45,
                witness_count=5,
                message_received="Greetings from Zeta Reticuli"
            )
        print(alien_contact2)

    except ValidationError as e:
        print(e)


if (__name__ == "__main__"):
    main()
