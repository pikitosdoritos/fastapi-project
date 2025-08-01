from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get('/', summary = 'Головна рука', tags = ['Основні ручки'])
def home():
    return 'Hello World! Smile)'

if __name__ == '__main__':
    uvicorn.run('main:app', reload = True)