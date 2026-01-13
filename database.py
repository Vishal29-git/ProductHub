from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url="postgresql://postgres:vishal2904@localhost:1234/ProductHub"

engine=create_engine(db_url)

session= sessionmaker(autocommit=False,autoflush=False, bind=engine )