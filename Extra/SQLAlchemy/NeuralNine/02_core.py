from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String

engine = create_engine("sqlite:///./test.db", echo=True)

meta = MetaData()

people = Table(
    "people",
    meta,
    Column("id", Integer, primary_key=True, index=True),
    Column("name", String, nullable=False),
    Column("age", Integer)
)

meta.create_all(engine)

# establishing connection
conn = engine.connect()

# Inserting records
# insert_stmt = people.insert().values(name="Krishna", age=28)
# result = conn.execute(insert_stmt)

# insert_stmt = people.insert().values(name="Kalyan", age=31)
# result = conn.execute(insert_stmt)

# Insert (using insert function)
# insert_stmt = insert(people).values(name="Ganesh", age=25)
# result = conn.execute(insert_stmt)

# insert_stmt = insert(people).values(name="Gokul", age=30)
# result = conn.execute(insert_stmt)

# conn.commit()

# Selecting records
# Selecting all records
# select_all_stmt = people.select()
# result = conn.execute(select_all_stmt).fetchall()
# for row in result:
#     print(row)

# Selecting filtered record
# select_where_stmt = people.select().where(people.c.name.like("K%"))
# result = conn.execute(select_where_stmt).fetchall()
# for row in result:
#     print(row)

# Updating records and then verifying it
# print("Before update")
# select_all_stmt = people.select()
# result = conn.execute(select_all_stmt).fetchall()
# for row in result:
#     print(row)

# ----------------------------------------------------------------------------------------------------------------
# .c means column, so people.c.name means the name column of the people table
# Here in where clause we have used .c because we are referring to the column of the table.
# We can also use people.columns.name instead of people.c.name.
# Here we cannot use name directly because it will be treated as a variable name and not as a column name.
# And in values() we use just column name without .c because we are referring to the column name directly.
# ----------------------------------------------------------------------------------------------------------------
# update_stmt = people.update().where(people.c.name == "Krishna").values(age=34)
# result = conn.execute(update_stmt)
# conn.commit()

# print("After update")
# select_all_stmt = people.select()
# result = conn.execute(select_all_stmt).fetchall()
# for row in result:
#     print(row)

# Deleting record and verifying it
# print("Before delete")
# select_all_stmt = people.select()
# result = conn.execute(select_all_stmt).fetchall()
# for row in result:
#     print(row)

# delete_stmt = people.delete().where(people.c.name == "Ganesh")
# result = conn.execute(delete_stmt)
# conn.commit()

# print("After delete")
# select_all_stmt = people.select()
# result = conn.execute(select_all_stmt).fetchall()
# for row in result:
#     print(row)
