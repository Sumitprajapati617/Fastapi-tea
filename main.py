from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()


class Tea(BaseModel):
    id: int
    name: str
    origin: str
    
    
teas: list[Tea] = []

@app.get("/")
def get_msg():
    return{"hii, how are u"}

@app.get("/teas")
def get_teas():
    return teas

@app.post("/teas")
def add_teas(tea: Tea):
    teas.append(tea)
    return tea

@app.put("/teas{tea_id}")
def update_teas(tea_id: int, updated_tea: Tea):
    for index , tea in enumerate(teas):
        if tea.id == tea_id:
            teas[index] = update_teas
            return update_teas
        return {"Error: Tea not found"}
    
    
    
@app.delete("/teas{tea_id}")
def deleted_teas(tea_id: int):
    for index, tea in enumerate(teas):
        if tea.id == tea.id:
            deleted = teas.pop(index)
            return deleted
        return ("error: tea not found")
        
 
