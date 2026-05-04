try:
    from pydantic import BaseModel, Field, ValidationError, model_validator
    from datetime import datetime
    from enum import Enum
    from typing import List, Self
except Exception as e:
    print(e)
    print(
        "please install pydantic using << pip install pydantic >>\n"
        "or activate the venv and try running the program again !"
    )
    exit(1)


class Rank(Enum):
    cadet = "cadet"
    officer = "officer"
    lieutenant = "lieutenant"
    captain = "captain"
    commander = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: List[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def validation(self) -> Self:
        issue = True
        ex_crew = 0
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")
        for member in self.crew:
            if (
                member.rank.value == "commander"
                or member.rank.value == "captain"
            ):
                issue = False
                break
        if issue is True:
            raise ValueError("Must have at least one Commander or Captain")
        for crew_mem in self.crew:
            if crew_mem.years_experience >= 5:
                ex_crew += 1
        if self.duration_days > 365 and ex_crew < len(self.crew) / 2:
            raise ValueError(
                "Long missions (> 365 days) need 50% "
                "experienced crew (5+ years)"
            )
        for crew_m in self.crew:
            if crew_m.is_active is False:
                raise ValueError("All crew members must be active")
        return self


def main() -> None:
    try:
        crew_mem1 = CrewMember(
            member_id="commor_01",
            name="Sarah Connor",
            rank="commander",
            age=36,
            specialization="Mission Command",
            years_experience=16,
            is_active=True,
        )
        crew_mem2 = CrewMember(
            member_id="smith_01",
            name="John Smith",
            rank="lieutenant",
            age=52,
            specialization="Navigation",
            years_experience=34,
            is_active=True,
        )
        crew_mem3 = CrewMember(
            member_id="jhonson_01",
            name="Alice Johnson",
            rank="officer",
            age=41,
            specialization="Engineering",
            years_experience=21,
            is_active=True,
        )

        mission = SpaceMission(
            mission_id="M2024_EUROPA",
            mission_name="Saturn Rings Research Mission",
            destination="Saturn Rings",
            launch_date=datetime(2024, 9, 18),
            duration_days=602,
            crew=[crew_mem1, crew_mem2, crew_mem3],
            mission_status="planned",
            budget_millions=1092.6,
        )
        mission_data = mission.model_dump()
        print(
            f"ID: {mission_data['mission_id']}\n"
            f"Destination: {mission_data['destination']}\n"
            f"Duration: {mission_data['duration_days']}\n"
            f"Budget: {mission_data['budget_millions']}\n"
            f"Crew_size: {len(mission_data['crew'])}\n"
            f"Crew members :\n"
            + "\n".join(
                f"{mem['name']} "
                f"({mem['rank'].value}) - {mem['specialization']}"
                for mem in mission_data["crew"]
            )
        )

        print("================================================")
        _1 = CrewMember(
            member_id="commor_01",
            name="Sarah Connor",
            rank="cadet",
            age=36,
            specialization="Mission Command",
            years_experience=16,
            is_active=True,
        )
        _2 = CrewMember(
            member_id="commor_01",
            name="Sarah Connor",
            rank="officer",
            age=36,
            specialization="Mission Command",
            years_experience=16,
            is_active=True,
        )
        _3 = CrewMember(
            member_id="commor_01",
            name="Sarah Connor",
            rank="cadet",
            age=36,
            specialization="Mission Command",
            years_experience=16,
            is_active=True,
        )
        _ = SpaceMission(
            mission_id="M2024_EUROPA",
            mission_name="Saturn Rings Research Mission",
            destination="Saturn Rings",
            launch_date=datetime(2024, 9, 18),
            duration_days=602,
            crew=[_1, _2, _3],
            mission_status="planned",
            budget_millions=1092.6,
        )
    except ValidationError as e:
        print("Expected validation error:")
        print(e.errors()[0]["msg"])


if __name__ == "__main__":
    try:
        print("\nSpace Mission Crew Validation")
        print("=" * 42 + "\n")
        main()
    except Exception as e:
        print(f"catched a {type(e).__name__}: {e}")
