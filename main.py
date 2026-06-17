from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from schemas import DataGet
from schemas import UserQuery
app = FastAPI(title='Cities API')


CITIES =[
    {id: 0, 'name': 'Бишкек', 'discribtion': 'Kyrgyzstan' }
]




@app.get("/get_data", response_model= list[DataGet])
def get_data(query: UserQuery):
    return DataGet(
        id = query.user_id,
        name=get_data['name'],
        discription= get_data['discribtion']
    )


    


