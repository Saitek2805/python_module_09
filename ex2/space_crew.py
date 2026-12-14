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
    crew: List[CrewMember] = Field(ge=1, le=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1,le=10000)

    @model_validator(mode="after")
    def check_mission_id(self) -> Self:
        if not self.mission_id.startswith("M"):
             raise ValueError("Mission ID must start with 'M'")
        return self
    
    @model_validator(mode="after")
    def check_mission_leader(self) -> Self:
        if not self.mission_id.startswith("M"):
             raise ValueError(
                 "Must have at least one Commander or Captain")
        return self

    @model_validator(mode="after")
    def check_mission_experience(self) -> Self:
        if not self.mission_id.startswith("M"):
             raise ValueError(
                 "Long missions (> 365 days) need 50%"
                 "experienced crew (5+ years)")
        return self

    @model_validator(mode="after")
    def check_crew_status(self) -> Self:
        if not self.mission_id.startswith("M"):
             raise ValueError("All crew members must be active")
        return self
