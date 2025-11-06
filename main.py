# main.py
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlmodel import SQLModel
from database import engine  # Corregido: asume que database/__init__.py exporta engine; si tienes database/session.py, cámbialo a from database.session import engine
from routes import patients, beds, surgeries, admissions, views, doctors, supplies, api


app = FastAPI(title='Gestión Hospitalaria - v5')

app.mount('/static', StaticFiles(directory='static'), name='static')
templates = Jinja2Templates(directory='templates')

app.include_router(api.router)
app.include_router(views.router)
app.include_router(patients.router)
app.include_router(beds.router)
app.include_router(surgeries.router)
app.include_router(admissions.router)
app.include_router(doctors.router)
app.include_router(supplies.router)

@app.on_event('startup')
def on_startup():
    SQLModel.metadata.create_all(engine)

@app.get('/', response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse('index.html', {'request': request})