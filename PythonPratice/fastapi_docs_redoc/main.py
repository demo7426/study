"""
Copyright (C), 2009-2012    , Hang Zhou Chang Chuan Co., Ltd.
文件名:	main.py
作  者:	钱锐      版: V1.0     新建日期: 2026.11.12
描  述: 实现fastapi的本地访问docs/redoc
备  注: 程序运行，cmd命令： uvicorn main:app --reload --host 127.0.0.1 --port 8080
修改记录:

  1.  日期: 2026.11.12
      作者: 钱锐
      内容:
          1) 此为模板第一个版本；
      版本:V1.0
"""

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.openapi.docs import (
    get_swagger_ui_html,
    get_redoc_html,
    get_swagger_ui_oauth2_redirect_html,
)

# 关闭默认CDN文档
app = FastAPI(docs_url=None, redoc_url=None)

# 挂载静态目录，资源由当前服务托管
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/docs", include_in_schema=False)
async def custom_swagger_ui_html():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title="离线API文档",
        oauth2_redirect_url=app.swagger_ui_oauth2_redirect_url,
        swagger_js_url="/static/swagger-ui-bundle.js",
        swagger_css_url="/static/swagger-ui.css",
    )

@app.get(app.swagger_ui_oauth2_redirect_url, include_in_schema=False)
async def swagger_redirect():
    return get_swagger_ui_oauth2_redirect_html()

@app.get("/redoc", include_in_schema=False)
async def custom_redoc_html():
    return get_redoc_html(
        openapi_url=app.openapi_url,
        title="离线ReDoc",
        redoc_js_url="/static/redoc.standalone.js",
    )

# 示例接口
@app.get("/")
def root():
    return {"msg": "离线内网服务"}
