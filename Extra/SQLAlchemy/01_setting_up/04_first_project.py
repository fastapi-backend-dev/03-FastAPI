from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Create an engine that stores data in the local directory's
# test.db file
engine = create_engine("sqlite:///./test.db")

# Create a declarative base class
Base = declarative_base()


# Define the Book mode
class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    author = Column(String(255), nullable=False)
    genre = Column(String(255))

    def __str__(self):
        return f"<Book(title='{self.title}', author='{self.author}', genre='{self.genre}')"


# Create all tables in the engine
Base.metadata.create_all(bind=engine)

# Create a session
Session = sessionmaker(bind=engine)
session = Session()

# Add a book
new_book = Book(title="To Kill a Mockingbird", author="Harper_lee", genre="Fiction")
session.add(new_book)
session.commit()

# Query the book
book = session.query(Book).filter_by(title="To Kill a Mockingbird").first()
print(book)

# Close the session
session.close()
