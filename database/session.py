from sqlmodel import create_engine, Session
import os
os.makedirs('database', exist_ok=True)
engine = create_engine('sqlite:///database/hospital.db', connect_args={'check_same_thread': False})
def get_session():
    with Session(engine) as s:
        yield s
