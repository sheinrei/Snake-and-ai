from fastapi import FastAPI
from .training import evaluate
app = FastAPI()


print("Serveur uvicorn runing")

@app.get("/snake/run/{number_run}")
def get_games(number_run:int):
    if not number_run :
        return{
            "success":False,
            "data" : None,
            "message" : "Le nombre de partie doit être renseignée"
        }

    data = []


    for i in range(number_run):
        run = evaluate("v1", 1)
        data.append(run)

    return {
        "success" : True,
        "data" : data,
        "message" : "Ok",
        "number_run" : number_run
    }