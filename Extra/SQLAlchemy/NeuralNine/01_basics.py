from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session

engine = create_engine("sqlite:///mydb.db", echo=True)

# Using connnect
# conn = engine.connect()
# conn.execute(text("CREATE TABLE IF NOT EXISTS people (name str, age int);"))
# conn.commit()

# Using session
session = Session(bind=engine)
session.execute(text("INSERT INTO people (name, age) VALUES ('Krishna', 28);"))
session.commit()
