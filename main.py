from sqlalchemy import create_engine, text
from sqlalchemy.orm import create_session

from models import Base


url = 'postgresql://odoo:Test1234=@localhost:5433/postgres'
# url = 'postgresql://postgres:postgres@localhost:5432/postgres'
engine = create_engine(url=url)
Base.metadata.create_all(bind=engine)

# with create_session(bind=engine) as session:
    # stmt = text('SELECT * FROM students')
    # rows = session.execute(stmt).all()

    # for s in rows:
    #     print(s)
