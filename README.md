# Health Insurance Premium Prediction

This project uses the Linear Regression model from the supplied notebook, with a FastAPI backend and an HTML/CSS/Bootstrap frontend.

## Project files

- `app.py` — FastAPI backend and prediction endpoint
- `model_insurance.pkl` — model generated using the coefficients reported by the supplied notebook
- `templates/index.html` — input form and prediction result
- `static/style.css` — page styling
- `train_model.py` — optional script to retrain from `Health_insurance.csv`

## Run in VS Code on Windows

1. Extract the ZIP and open the `Health_Insurance_Premium_Prediction` folder in VS Code.
2. Open Terminal > New Terminal.
3. Install the dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Start the app:

   ```powershell
   python -m uvicorn app:app --reload
   ```

5. Open this address in your browser:

   `http://127.0.0.1:8000`

## Retraining from your dataset (optional)

Copy `Health_insurance.csv` into this folder and run:

```powershell
python train_model.py
```

This follows the notebook's encoding: female = 1, male = 0, smoker yes = 1, smoker no = 0. The model predicts `charges`; the dataset's `region` column is not used by the notebook model.

## Note

The provided model file is reconstructed from the Linear Regression coefficients and intercept shown in the uploaded notebook. For the closest match to your original training run, retrain with the original `Health_insurance.csv` using `train_model.py`. The result is an educational estimate, not an official insurance quote.
