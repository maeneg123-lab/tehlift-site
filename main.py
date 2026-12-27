from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

# Подключаем статику и шаблоны
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# 1. Главная страница
@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@app.get("/about", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="about.html")

@app.get("/sertif", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="sertif.html")


@app.get("/document", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="dacuments.html")

@app.get("/ucheb_center", response_class=HTMLResponse)
async def read_root(request: Request):
    result = [{'name':"Бланк заявки на обучение от юридического лица", "href":"/http://техлифт.рф/download/Zajavka-na-obuchenie-na-rabochie-special_nosti-ot-juridicheskogo-lica.doc"}, {'name':"Бланк заявки на обучение от физического лица", "href":"/http://техлифт.рф/download/Zajavka-na-rabochie-special_nosti-ot-fizicheskogo-lica.docx"}]
    return templates.TemplateResponse(request=request, name="zayavki.html", context={"result":result})

@app.get("/zayavki", response_class=HTMLResponse)
async def read_root(request: Request):
    result = [{'name':"Учебного центра", "href":"/tehlift/ucheb_center"}, {'name':"Испытательного центра", "href":"/tehlift/ispit_center"}, {'name':"Экспертной организации", "href":"/tehlift/expert_center"}]
    return templates.TemplateResponse(request=request, name="zayavki.html", context={"result":result})
