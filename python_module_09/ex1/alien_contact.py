try:
    from pydantic import BaseModel, Field, ValidationError, model_validator
    from datetime import datetime
    from enum import Enum
    from typing import Self
except Exception as e:
    print(e)
    print(
        "please install pydantic using << pip install pydantic >>\n"
        "or activate the venv and try running the program again !"
    )
    exit(1)


class ContactType(Enum):
    radio = "radio"
    visual = "visual"
    physical = "physical"
    telepathic = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str = Field(max_length=500, default=None)
    is_verified: bool = Field(default=False)

    @model_validator(mode="after")
    def validate_data(self) -> Self:
        if self.contact_id[:2] != "AC":
            raise ValueError("Contact ID must start with 'AC'")
        elif (
            self.contact_type.value == "physical" and self.is_verified is False
        ):
            raise ValueError("Physical contact reports must be verified")
        elif (
            self.contact_type.value == "telepathic" and self.witness_count < 3
        ):
            raise ValueError(
                "Telepathic contact requires at least 3 witnesses"
            )
        elif self.signal_strength > 7.0 and not self.message_received:
            raise ValueError(
                "Strong signals (> 7.0) should include received messages"
            )
        return self


def main() -> None:
    try:
        ac_ins = AlienContact(
            contact_id="AC_2024_001",
            timestamp=datetime(2026, 3, 5),
            location="Area 51, Nevada",
            contact_type="radio",
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=5,
            message_received="Greetings from Zeta Reticuli",
        )
        info = ac_ins.model_dump()
        print(
            f"ID: {info['contact_id']}\n"
            f"Type: {info['contact_type'].value}\n"
            f"Location: {info['location']}\n"
            f"Signal: {info['signal_strength']}/10\n"
            f"Duration: {info['duration_minutes']} minutes\n"
            f"Witnesses: {info['witness_count']}\n"
            f"Message: {info['message_received']}\n"
            if info["message_received"]
            else ""
        )
        print("\n" + "=" * 42)
        _ = AlienContact(
            contact_id="AC_1982",
            timestamp=datetime(2025, 3, 5),
            location="Area 51, NYC",
            contact_type="telepathic",
            signal_strength=3.5,
            duration_minutes=45,
            witness_count=2,
            message_received="Everything is fine guys !",
        )
    except ValidationError as e:
        print("Expected validation error:")
        print(e.errors()[0]["msg"])


if __name__ == "__main__":
    try:
        print("\nAlien Contact Log Validation")
        print("=" * 42 + "\n")
        main()
    except Exception as e:
        print(f"catched a {type(e).__name__}: {e}")
