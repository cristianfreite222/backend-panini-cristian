from typing import List, Optional
from fastapi import FastAPI, HTTPException
from sqlmodel import Field, SQLModel, Session, create_engine, select

DATABASE_URL = "sqlite:///./app.db"
motor = create_engine(DATABASE_URL, echo=False)

class Confederacion(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str

class Ciudad(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str

class Tipo(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str

class Carta(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    tipo_id: int
    nivel_poder: int
    ciudad_id: Optional[int] = None
    url_imagen: Optional[str] = None

class Equipo(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    pais: str
    confederacion_id: Optional[int] = None
    veces_campeon_mundial: int = 0
    url_escudo: Optional[str] = None

class Jugador(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    edad: Optional[int] = None
    equipo_id: Optional[int] = None
    url_imagen: Optional[str] = None
    regate: int = 0
    velocidad: int = 0
    control_balon: int = 0
    pase: int = 0
    disparo: int = 0

app = FastAPI(title="API de Cartas y Panini 2026")

def crear_tablas():
    SQLModel.metadata.create_all(motor)

@app.on_event("startup")
def al_iniciar():
    crear_tablas()

def obtener_sesion():
    return Session(motor)

@app.post("/cartas/", response_model=Carta)
def crear_carta(carta: Carta):
    with obtener_sesion() as sesion:
        sesion.add(carta)
        sesion.commit()
        sesion.refresh(carta)
        return carta

@app.get("/cartas/", response_model=List[Carta])
def listar_cartas():
    with obtener_sesion() as sesion:
        return sesion.exec(select(Carta)).all()

@app.get("/equipos/", response_model=List[Equipo])
def listar_equipos():
    with obtener_sesion() as sesion:
        return sesion.exec(select(Equipo)).all()
