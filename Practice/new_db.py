# create_engine is a function that creates a new SQLAlchemy engine instance.
# It is used to connect to a database and execute SQL statements.
# The create_engine function takes a database URL as an argument, which specifies the type of database and the connection details.
# Think of an engine as a "bridge" between your Python code and the database.
# Example: If you want to connect to a PostgreSQL database, you would use a database URL like
# "postgresql://username:password@localhost/mydatabase".
from sqlalchemy import create_engine

# sessionmaker is used to create new session instances that can be used to interact with the database.
# It takes an engine instance as an argument and returns a new sessionmaker class that can be used to create new session instances.
# Think of a session as a "workspace" for your database operations.
# You can add, update, and delete records in the session, and then commit those changes to the database when you're ready.
from sqlalchemy.orm import sessionmaker

# declarative_base is a function that creates a new base class.
# Base classes are used to define the structure of the database tables and to map Python classes to database tables.
# Think of a base class as a blueprint for your database tables.
# You can define your own classes that inherit from the base class, and those classes will automatically be mapped to the corresponding database tables.
# Example: If you define a class called "User" that inherits from the base class,
# SQLAlchemy will automatically create a table called "users" in the database to store instances of the User class.
from sqlalchemy.ext.declarative import declarative_base

# The database URL specifies the type of database and the connection details.
# In this case, we are using SQLite as the database, and the database file is located in the current directory with the name "test.db".
SQLITE_DATABASE_URL = "sqlite:///./test.db"

# engine is an instance of the SQLAlchemy engine that is created using the create_engine function and the database URL.
engine = create_engine(SQLITE_DATABASE_URL)

# SessionLocal is a sessionmaker class that is created using the sessionmaker function and the engine instance.
# It is used to create new session instances that can be used to interact with the database.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base is a base class that is created using the declarative_base function.
# It is used to define the structure of the database tables and to map Python classes to database tables.
Base = declarative_base()
