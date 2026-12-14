from datetime import datetime as date
from enum import Enum
from typing import List, Self

from pydantic import BaseModel, Field, ValidationError, model_validator


class Rank(Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3,max_length=10)
    name: str = Field(min_length=2,max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3,max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: date
    duration_days: int = Field(ge=1, le=3650)
    crew: List[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1,le=10000)

    @model_validator(mode="after")
    def check_mission_id(self) -> Self:
        if not self.mission_id.startswith("M"):
             raise ValueError("Mission ID must start with 'M'")
        return self
    
    @model_validator(mode="after")
    def check_mission_leader(self) -> Self:
        if not any(member.rank in (Rank.COMMANDER, Rank.CAPTAIN)
               for member in self.crew):
             raise ValueError(
                 "Must have at least one Commander or Captain")
        return self

    @model_validator(mode="after")
    def check_mission_experience(self) -> Self:
        if self.duration_days > 365:
            experienced = sum(
            member.years_experience >= 5
            for member in self.crew)
        if experienced / len(self.crew) < 0.5:
            raise ValueError(
                "Long missions (> 365 days) need 50% "
                "experienced crew (5+ years)")
        return self

    @model_validator(mode="after")
    def check_crew_status(self) -> Self:
        if not all(member.is_active for member in self.crew):
             raise ValueError("All crew members must be active")
        return self



def main() -> None:
    print("Space Mission Crew Validation")
    print("=========================================")

    # First instance: Valid mission
    try:
        valid_crew = [
            CrewMember(
                member_id="C001",
                name="Sarah Connor",
                rank=Rank.COMMANDER,
                age=40,
                specialization="Mission Command",
                years_experience=15
            ),
            CrewMember(
                member_id="C002",
                name="John Smith",
                rank=Rank.LIEUTENANT,
                age=35,
                specialization="Navigation",
                years_experience=8
            ),
            CrewMember(
                member_id="C003",
                name="Alice Johnson",
                rank=Rank.OFFICER,
                age=30,
                specialization="Engineering",
                years_experience=6
            )
        ]

        mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date=date(2027, 5, 15),
            duration_days=900,
            crew=valid_crew,
            budget_millions=2500.0
        )

        print("Valid mission created:")
        print(f"Mission: {mission.mission_name}")
        print(f"ID: {mission.mission_id}")
        print(f"Destination: {mission.destination}")
        print(f"Duration: {mission.duration_days} days")
        print(f"Budget: ${mission.budget_millions}M")
        print(f"Crew size: {len(mission.crew)}")
        print("Crew members:")

        for member in mission.crew:
            print(
                f"- {member.name} ({member.rank.value}) "
                f"- {member.specialization}"
            )

    except ValidationError as error:
        print(error)

    print("=========================================")

    # Second instance: Invalid mission
    try:
        invalid_crew = [
            CrewMember(
                member_id="C004",
                name="John Smith",
                rank=Rank.LIEUTENANT,
                age=35,
                specialization="Navigation",
                years_experience=8
            ),
            CrewMember(
                member_id="C005",
                name="Alice Johnson",
                rank=Rank.OFFICER,
                age=30,
                specialization="Engineering",
                years_experience=6
            )
        ]

        SpaceMission(
            mission_id="M2025_MARS",
            mission_name="Mars Research Mission",
            destination="Mars",
            launch_date=date(2027, 8, 20),
            duration_days=180,
            crew=invalid_crew,
            budget_millions=1500.0
        )

    except ValidationError:
        print("Expected validation error:")
        print("Mission must have at least one Commander or Captain")

    print("=========================================")


if __name__ == "__main__":
    main()

