from fastapi import FastAPI
import uvicorn
from mysite.api import predict_diabete

diabete_app = FastAPI()
diabete_app.include_router(predict_diabete.predict_router)

if __name__ == '__main__':
    uvicorn.run(diabete_app, host='127.0.0.1', port=8001)