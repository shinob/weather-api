# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

天気予報API - A Python web API that fetches today's weather forecast from Japan Meteorological Agency (JMA) public data.

## Commands

```bash
# Setup
python3 -m venv venv
./venv/bin/pip install -r requirements.txt

# Run CLI
./venv/bin/python weather.py <area_code>

# Run web server (default port 8000)
./venv/bin/python app.py
PORT=3000 ./venv/bin/python app.py  # custom port
```

## Architecture

- **app.py**: FastAPI web server with single `/forecast?area_code=` endpoint
- **weather.py**: Core logic for fetching and parsing JMA forecast data
  - `get_area_info()`: Resolves area codes (市区町村/地域/都道府県) to office codes by traversing JMA's hierarchy (class20s → class15s → class10s → offices)
  - `get_today_forecast()`: Fetches forecast JSON and extracts today's weather, precipitation probability (pops), and temperatures

## JMA Data Sources

- Area codes: `https://www.jma.go.jp/bosai/common/const/area.json`
- Forecast data: `https://www.jma.go.jp/bosai/forecast/data/forecast/{office_code}.json`

Area code types: 市区町村コード (e.g., 3220100=松江市), 地域コード (e.g., 320010=東部), 都道府県コード (e.g., 320000=島根県)
