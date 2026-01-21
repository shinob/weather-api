"""天気予報取得Web API"""

from fastapi import FastAPI, HTTPException, Query
from weather import get_today_forecast

app = FastAPI(title="天気予報API", description="気象庁のデータから今日の天気予報を取得するAPI")


@app.get("/forecast")
def forecast(area_code: str = Query(..., description="地域コード（例: 3220100 = 松江市）")):
    """指定した地域の今日の天気予報を取得する"""
    try:
        result = get_today_forecast(area_code)
        return result
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"天気予報の取得に失敗しました: {str(e)}")


if __name__ == "__main__":
    import os
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
