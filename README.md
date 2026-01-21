# 天気予報API

気象庁のJSONデータから今日の天気予報を取得するWeb API

## セットアップ

```bash
python3 -m venv venv
./venv/bin/pip install -r requirements.txt
```

## 使い方

### コマンドラインで実行

```bash
./venv/bin/python weather.py <area_code>
```

例：
```bash
./venv/bin/python weather.py 3220100  # 松江市
```

### Web APIとして起動

```bash
./venv/bin/python app.py
```

ポート番号を変更する場合：
```bash
PORT=3000 ./venv/bin/python app.py
```

### APIエンドポイント

```
GET /forecast?area_code=<area_code>
```

例：
```bash
curl "http://localhost:8000/forecast?area_code=3220100"
```

## レスポンス

```json
{
  "area": "松江市",
  "date": "2026-01-22",
  "weather": "雪　所により　雷　を伴う",
  "weather_code": "400",
  "pops": ["60", "60", "50", "50"],
  "temps": {
    "min": "3",
    "max": "3"
  },
  "fetched_at": "2026-01-22T05:56:07.349442",
  "report_datetime": "2026-01-22T05:00:00+09:00"
}
```

| フィールド | 説明 |
|-----------|------|
| area | 地域名 |
| date | 予報対象日（今日） |
| weather | 天気の説明 |
| weather_code | 天気コード |
| pops | 6時間ごとの降水確率（今日の分） |
| temps | 最低気温・最高気温 |
| fetched_at | 取得日時 |
| report_datetime | 気象庁の発表日時 |

## 地域コード

地域コードは気象庁の地域コードを使用します。

- 市区町村コード（例: 3220100 = 松江市）
- 地域コード（例: 320010 = 東部）
- 都道府県コード（例: 320000 = 島根県）

地域コード一覧: https://www.jma.go.jp/bosai/common/const/area.json

## Ubuntuでデーモンとして利用

`weather-api.service` を使用してsystemdサービスとして動作させることができます。

```bash
sudo cp -r . /opt/weather-api
sudo chown -R www-data:www-data /opt/weather-api
sudo cp weather-api.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable weather-api
sudo systemctl start weather-api
```
