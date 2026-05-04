try:
    from pydantic import BaseModel, Field, ValidationError
    from datetime import datetime
except Exception as e:
    print(e)
    print(
        "please install pydantic using << pip install pydantic >>\n"
        "or activate the venv and try running the program again !"
    )
    exit(1)


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: str = Field(max_length=200, default=None)


def main() -> None:
    sp_ins = SpaceStation(
        station_id="ISS001",
        name="International Space Station",
        crew_size=6,
        power_level=85.5,
        oxygen_level=92.3,
        last_maintenance=datetime(2026, 3, 4),
        notes=(
            "next maintenance will take place"
            f"next friday {datetime(2026, 3, 13)}"
        ),
    )
    info = sp_ins.model_dump()
    print("Valid station created:")
    print(
        f"ID: {info['station_id']}\n"
        f"Name: {info['name']}\n"
        f"Crew: {info['crew_size']}\n"
        f"Power: {info['power_level']}%\n"
        f"Oxygen: {info['oxygen_level']}%\n"
        f"Last Maintenance: {info['last_maintenance']}\n"
        f"Status: {'Operational' if info['is_operational'] else 'inactive'}\n"
        f"message from team:\n**{info['notes']}**"
    )
    print("\n" + "=" * 42 + "\n")
    print("Expected validation error:")
    try:
        _ = SpaceStation(
            station_id="IIISSSPPPPWEDFWD",
            name="International Space Station",
            crew_size=120,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=datetime(2026, 3, 4),
            notes=(
                "next maintenance will take place "
                f"next friday {datetime(2026, 3, 13)}"
            ),
        )
    except ValidationError as e:
        raise Exception(f"error occurred, details:\n{e}")


try:
    print("\nSpace Station Data Validation")
    print("=" * 42 + "\n")
    main()

except Exception as e:
    print(f"catched a {type(e).__name__}: {e}")
