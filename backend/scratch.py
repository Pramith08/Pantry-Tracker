# from sqlalchemy import create_engine, select, String
# from sqlalchemy.engine import URL
# from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session
# from dotenv import load_dotenv
# import os

# load_dotenv()

# USER = os.getenv("user")
# PASSWORD = os.getenv("password")
# HOST = os.getenv("host")
# PORT = os.getenv("port")
# DBNAME = os.getenv("dbname")

# DATABASE_URL = URL.create(drivername="postgresql+psycopg2",
#                           username=USER,
#                           password=PASSWORD,
#                           host=HOST,
#                           port=PORT,
#                           database=DBNAME,
# )

# engine = create_engine(DATABASE_URL)

# class Base(DeclarativeBase):
#     pass

# class Location(Base):
#     __tablename__ = "location"

#     id: Mapped[int] = mapped_column(primary_key=True)
#     name: Mapped[str] = mapped_column(String, nullable=False)

# Base.metadata.create_all(engine)

# with Session(engine) as session:
#     session.add(Location(name = "Main Store Room 2"))
#     session.add(Location(name = "Kitchen Pantry 2"))
#     session.commit()

# with Session(engine) as session:
#     for loc in session.scalars(select(Location)):
#         print(loc.id, loc.name)