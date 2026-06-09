# from sqlalchemy import create_engine, text
# from sqlalchemy.orm import create_session
# from dotenv import load_dotenv
# import os

# from models import Base
# load_dotenv()


# url = os.getenv('DB_URL')
# engine = create_engine(url=url)
# Base.metadata.create_all(bind=engine)

# # # with create_session(bind=engine) as session:
# #     # stmt = text('SELECT * FROM students')
# #     # rows = session.execute(stmt).all()

# #     # for s in rows:
# #     #     print(s)