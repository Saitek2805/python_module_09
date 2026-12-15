from datetime import datetime as date

from pydantic import BaseModel, Field, ValidationError


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0, le=100)
    oxygen_level: float = Field(ge=0, le=100)
    last_maintenance: date = Field()
    is_operational: bool = Field(default=True)
    notes: str | None = Field(max_length=200, default=None)


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")

    station = SpaceStation(
        station_id="ISS001",
        name="International Space Station",
        crew_size=6,
        power_level=85.5,
        oxygen_level=92.3,
        last_maintenance=date.now()
    )

    print("Valid station created:")
    print("ID:", station.station_id)
    print("Name:", station.name)
    print("Crew:", station.crew_size, "people")
    print("Power:", f"{station.power_level}%")
    print("Oxygen:", f"{station.oxygen_level}%")
    # print("maintenance", f"{station.last_maintenance}")
    print("Status:", "Operational" if station.is_operational
          else "Not operational")

    print("\n========================================")

    print("Expected validation error:")

    try:
        SpaceStation(
            station_id="ISS002",
            name="Mars Research Station",
            crew_size=25,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=date.now()
        )
    except ValidationError as error:
        print(error.errors()[0]["msg"])


if __name__ == "__main__":
    main()
