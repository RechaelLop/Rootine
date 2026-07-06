from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime, date
from enum import Enum

class PlantType(str, Enum):
    FLOWERING = "flowering"
    NON_FLOWERING = "non-flowering"
    FRUIT = "fruit"
    VEGETABLE = "vegetable"
    HERB = "herb"

class LocationType(str, Enum):
    INDOOR = "indoor"
    OUTDOOR = "outdoor"

class PlantBase(SQLModel):
    name: str = Field(index=True)
    type: PlantType
    location: LocationType
    potted: bool = False
    water_interval_days: int
    fertilize_interval_days: Optional[int] = None
    trim_interval_days: Optional[int] = None
    soil_change_interval_days: Optional[int] = None
    sunlight_check: bool = False
    harvest_interval_days: Optional[int] = None
    notes: Optional[str] = None

class Plant(PlantBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationships will be added later
    tasks: List["Task"] = Relationship(back_populates="plant")

class TaskStatus(str, Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    SKIPPED = "skipped"

class TaskType(str, Enum):
    WATER = "water"
    FERTILIZE = "fertilize"
    TRIM = "trim"
    SOIL_CHANGE = "soil_change"
    SUNLIGHT_CHECK = "sunlight_check"
    HARVEST = "harvest"

class TaskBase(SQLModel):
    plant_id: int = Field(foreign_key="plant.id")
    task_type: TaskType
    due_date: date
    status: TaskStatus = Field(default=TaskStatus.PENDING)
    completed_at: Optional[datetime] = None

class Task(TaskBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    plant: Plant = Relationship(back_populates="tasks")

class CareRuleTemplate(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    plant_type: PlantType
    location: LocationType
    potted: bool
    task_type: TaskType
    interval_days: int
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)