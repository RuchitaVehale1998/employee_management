from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Annotated, TypedDict, override

from fastapi import Depends, FastAPI
from pydantic import BaseModel
from sqlmodel import Field, SQLModel, Session, create_engine

app = FastAPI()

sqlite_filename = "database.db"
sqlite_url = f"sqlite:///{sqlite_filename}"
engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})

def create_database_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]


class Employee(SQLModel, table=True):
    name: str = Field(index=True)
    id: int | None = Field(default = None, primary_key=True)
    
@app.on_event("startup")
def on_startup():
    create_database_tables()


@app.post("/employee")
async def create_employee(employee: Employee, session: SessionDep) -> Employee:
    session.add(employee)
    session.commit()
    session.refresh(employee)

    return employee
