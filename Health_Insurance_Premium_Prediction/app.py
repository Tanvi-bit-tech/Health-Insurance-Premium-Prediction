from pathlib import Path
import pickle

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model_insurance.pkl"

app = FastAPI(title="Health Insurance Premium Prediction")

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")

with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"prediction": None, "error": None}
    )


@app.post("/predict", response_class=HTMLResponse)
async def predict(
    request: Request,
    age: int = Form(...),
    sex: str = Form(...),
    bmi: float = Form(...),
    children: int = Form(...),
    smoker: str = Form(...)
):
    if age < 1 or age > 120:
        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={"prediction": None, "error": "Please enter an age between 1 and 120."}
        )

    if bmi <= 0 or bmi > 100:
        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={"prediction": None, "error": "Please enter a valid BMI."}
        )

    if children < 0 or children > 20:
        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={"prediction": None, "error": "Please enter a valid number of children."}
        )

    # Match the encoding used in the supplied notebook:
    # female = 1, male = 0; yes smoker = 1, no smoker = 0.
    sex_value = 1 if sex == "female" else 0
    smoker_value = 1 if smoker == "yes" else 0

    input_data = [[age, sex_value, bmi, children, smoker_value]]
    predicted_charges = float(model.predict(input_data)[0])
    predicted_charges = max(0, predicted_charges)

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "prediction": round(predicted_charges, 2),
            "error": None,
            "submitted": {
                "age": age,
                "sex": sex,
                "bmi": bmi,
                "children": children,
                "smoker": smoker
            }
        }
    )
