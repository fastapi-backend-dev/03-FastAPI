from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Create an engine that stores data in the local directory's
# test.db file.
engine = create_engine("sqlite:///test.db")


# Create a declarative base class
class Base(DeclarativeBase):
    pass


# Define the Book model
class Books(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(250), nullable=False)
    author = Column(String(250), nullable=False)
    genre = Column(String(100))

    def __str__(self):
        return f"<Book(id={self.id}, title={self.title}, author={self.author}, genre={self.genre})>"


# Create all tables in the engine
Base.metadata.create_all(bind=engine)

# Create a session
Session = sessionmaker(bind=engine)
session = Session()

# Add a book
book1 = Books(title="My first book", author="Krishna", genre="Fiction")
book2 = Books(title="My second book", author="Kalyan", genre="Romance")
book3 = Books(title="My third book", author="Krishna", genre="Comedy")

# session.add(book1)
# session.add(book2)
# session.add(book3)

# session.commit()

# Query the book
# books = session.query(Books).filter_by(title="My second book")
book = session.query(Books).filter_by(title="My second book").first()
print(book)

# Close the session
session.close()
