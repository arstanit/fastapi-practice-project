import pydantic

class UserQuery(pydantic.BaseModel):
    user_id: int = pydantic.Field (..., gt=0, description = 'ID пользователя' )

class DataGet(pydantic.BaseModel):
    id: int
    name: str
    discription: str
