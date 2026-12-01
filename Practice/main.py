import models
from database import engine, SessionLocal
from models import Todo

# The create_all method creates the database tables that are defined in the models, if they do not already exist.
models.Base.metadata.create_all(bind=engine)

db = SessionLocal()  # Create a new session instance to interact with the database
print(db.query(models.Todo).all())  # Query all Todo items from the database and print them

todo_item = Todo(title="Buy groceries", description="Milk, Eggs, Bread", priority=1, completed=False)  # Create a new Todo item
db.add(todo_item)  # Add the new Todo item to the session
db.commit()  # Commit the changes to the database
db.refresh(todo_item)  # Refresh the Todo item to get the updated state from the database

print(todo_item)  # Print the newly created Todo item
print(db.query(models.Todo).all()[0].description)  # Select the first Todo item from the database and print its description
