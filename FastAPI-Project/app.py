from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import UserInput
from model.predict import predict_output,model,MODEL_VERSION

app = FastAPI()

@app.get('/')
def home():
    return {'message':'this is home'}

@app.get('/health')
def health_check():
    return {
        'status':'OK',
        'version':MODEL_VERSION,
        'model_loaded':model is not None
    }

@app.post('/predict')
def product_premium(data: UserInput):
    user_input={
        'bmi':data.bmi,
        'age_group':data.age_group,
        'lifestyle_risk':data.life_style_risk,
        'city_tier':data.city_tier,
        'occupation':data.occupation,
        'income_lpa':data.income_lpa
    }


    try:
        prediction=predict_output(user_input)
        return JSONResponse(status_code=200,content={'predicted_category':prediction})
    except Exception as e:
        return JSONResponse(status_code=500,content=str(e))