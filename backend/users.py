from pydantic import BaseModel


class User(BaseModel):
    username: str
    password: str
    role: str


USERS = [

    User(
        username="ahmed",
        password="finance123",
        role="finance"
    ),

    User(
        username="fatima",
        password="hr123",
        role="hr"
    ),

    User(
        username="bilal",
        password="eng123",
        role="engineering"
    ),

    User(
        username="hamza",
        password="marketing123",
        role="marketing"
    ),

    User(
        username="ceo",
        password="admin123",
        role="ceo"
    ),

]