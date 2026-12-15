from datetime import datetime as date
from enum import Enum
from typing import Self

from pydantic import BaseModel, Field, ValidationError, model_validator


class ContactType(Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: date = Field()
    location: str = Field(min_length=3, max_length=300)
    contact_type: ContactType
    signal_strength: float = Field(ge=0, le=10)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str | None = Field(default=None,
                                         max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode="after")
    def check_contact_id(self) -> Self:
        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with 'AC'")
        return self

    @model_validator(mode="after")
    def check_physical(self) -> Self:
        if self.contact_type.value == "physical":
            if not self.is_verified:
                raise ValueError(
                    "Physical contact reports must be verified")
        return self

    @model_validator(mode="after")
    def check_telepathic(self) -> Self:
        if self.contact_type.value == "telepathic":
            if self.witness_count < 3:
                raise ValueError(
                    "Telepathic contact requires at least 3 witnesses")
        return self

    @model_validator(mode="after")
    def check_strong_signal(self) -> Self:
        if self.signal_strength > 7.0:
            if not self.message_received:
                raise ValueError(
                    "Strong signals (> 7.0) should include received messages")
        return self


def main() -> None:
    contact = AlienContact(
        contact_id="AC_2024_001",
        timestamp=date.now(),
        location="Area 51, Nevada",
        contact_type=ContactType.RADIO,
        signal_strength=8.5,
        duration_minutes=45,
        witness_count=5,
        message_received="Greetings from Zeta Reticuli"
    )

    print("Valid contact report:")
    print("ID:", contact.contact_id)
    print("Type:", contact.contact_type.value)
    print("Location:", contact.location)
    print(f"Signal: {contact.signal_strength}/10")
    print("Duration:", contact.duration_minutes, "minutes")
    print("Witnesses:", contact.witness_count)
    print(f"Message: '{contact.message_received}'")

    print("======================================")
    print("Expected validation error:")

    try:
        AlienContact(
            contact_id="AC_2024_002",
            timestamp=date.now(),
            location="Nevada Desert",
            contact_type=ContactType.PHYSICAL,
            signal_strength=5.0,
            duration_minutes=20,
            witness_count=2,
        )
    except ValidationError as error:
        print(error.errors()[0]["msg"])


if __name__ == "__main__":
    main()
