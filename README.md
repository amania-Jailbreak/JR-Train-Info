# JR-Train-Info

Y!乗換案内で使用されている API を Python で使用できるようにしました

## インストール

```
pip install requests
```

## 使い方

### 1. モジュールのインポート

```python
from main import YahooTransitAPI, TimetableFormatter
```

### 2. API で経路情報を取得

```python
api = YahooTransitAPI()
response = api.navi_search(
    start="東京",  # 出発駅
    end="千葉",   # 到着駅
    time=None,    # 指定しない場合は現在時刻
    results=3,    # 取得する経路数
    detail="full" # 詳細情報
)
```

### 3. データの整形・抽出

```python
# 駅名の抽出
start_station, end_station = YahooTransitAPI.extract_station_names(response)

# 各ルートのEdge（区間情報）リスト取得
edges_list = YahooTransitAPI.extract_route_edges(response)

# 時刻整形
dep_time = YahooTransitAPI.format_time("202508111200")  # → '12:00'
```

## クラス一覧

-   `YahooTransitAPI`: Yahoo Transit API へのリクエスト・データ整形用静的メソッド

## 注意事項

-   このツールは非公式なものです 自己責任でご使用ください
-   このツールは GPT5 をサポートに制作しました
