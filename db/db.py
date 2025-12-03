from sqlmodel import create_engine, SQLModel, Session

engine = create_engine(f"sqlite:///book_database.db", echo=True)
SQLModel.metadata.create_all(engine)


def get_db():
    with Session(engine) as session:
        yield session
