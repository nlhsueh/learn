"""
nLearn Python 課程 — Ch 10 完整程式碼範例集
章節：Ch 10：資料持久化與網路 API 串接
說明：可直接於 VS Code、終端機或 Google Colab 中執行各段範例。
"""

# ============================================================
# P.04 JSON 序列化與反序列化：跨語言最通用的資料交換格式 (json_demo.py)
# ============================================================
def demo_p04():
    print("\n--- P.04: json_demo.py ---")
    import json

    state = {
    'store': '逢甲手沖咖啡',
    'inventory': {'拿鐵': 3, '司康': 1},
    'is_open': True,
    }

    # 1. 轉成易讀的 JSON 字串（ensure_ascii=False 讓中文不變 \uXXXX！）
    text = json.dumps(state, ensure_ascii=False, indent=2)
    print('=== JSON 字串 ===')
    print(text)

    # 2. 從 JSON 字串還原回 Python 字典
    restored = json.loads(text)
    print('還原後司康庫存：', restored['inventory']['司康'], '| 型態：', type(restored).__name__)

# ============================================================
# P.05 CSV 表格處理：csv.DictReader 告別脆弱的 split(',') (csv_dict_demo.py)
# ============================================================
def demo_p05():
    print("\n--- P.05: csv_dict_demo.py ---")
    import csv
    import io

    csv_text = """item,price,qty
    拿鐵,120,2
    司康,75,3
    美式,90,1"""

    # 用 csv.DictReader 讀取：每一列自動變成有欄位名的字典！
    reader = csv.DictReader(io.StringIO(csv_text))
    rows = list(reader)
    total = sum(int(r['price']) * int(r['qty']) for r in rows)

    print('讀入筆數：', len(rows), '| 第 1 筆：', rows[0])
    print('總銷售額：', total, '元')

# ============================================================
# P.06 升級 Ch 09 咖啡廳：幫物件加上 to_dict() 與 from_dict() 存檔！ (member_persist.py)
# ============================================================
def demo_p06():
    print("\n--- P.06: member_persist.py ---")
    import json

    class Member:
    def __init__(self, mid: str, name: str, points: int = 0):
    self.mid, self.name, self.points = mid, name, points

    def to_dict(self) -> dict:
    """把物件轉成可存進 JSON 的純字典。"""
    return {'mid': self.mid, 'name': self.name, 'points': self.points}

    @classmethod
    def from_dict(cls, data: dict) -> 'Member':
    """從 JSON 字典還原成真正的 Member 物件！"""
    return cls(data['mid'], data['name'], data['points'])

    # 1. 打烊存檔：物件清單 -> JSON 字串
    members = [Member('M01', '宇軒', 36), Member('M02', '小美', 120)]
    saved_json = json.dumps([m.to_dict() for m in members], ensure_ascii=False)
    print('存檔內容：', saved_json)

    # 2. 隔天開店讀檔：JSON 字串 -> 還原回 Member 物件清單！
    loaded = [Member.from_dict(d) for d in json.loads(saved_json)]
    print('隔天讀回：', loaded[0].name, '點數：', loaded[0].points)

# ============================================================
# P.08 呼叫真實 REST API：requests.get() ＋ params ＋ resp.json() (fetch_weather.py)
# ============================================================
def demo_p08():
    print("\n--- P.08: fetch_weather.py ---")
    import requests

    url = 'https://api.open-meteo.com/v1/forecast'
    params = {
    'latitude': 24.18,         # 台中逢甲緯度
    'longitude': 120.65,       # 經度
    'current_weather': True,
    }

    # 1. 發送 GET 請求（務必加 timeout 防卡死！）
    resp = requests.get(url, params=params, timeout=5)
    # 2. 若狀態碼是 4xx / 5xx，立刻拋出例外不繼續亂解析
    resp.raise_for_status()
    # 3. 直接把回傳的 JSON 解析成 Python 字典！
    data = resp.json()
    cw = data['current_weather']
    print(f"目前氣溫：{cw['temperature']}°C｜風速：{cw['windspeed']} km/h")

# ============================================================
# P.09 網路不穩怎麼辦？timeout ＋ 指數退避重試（Exponential Backoff） (api_retry.py)
# ============================================================
def demo_p09():
    print("\n--- P.09: api_retry.py ---")
    # 模擬不穩定的網路 API：前 2 次失敗（503），第 3 次成功！
    attempts_log = []

    def fake_fetch(call_no: int) -> dict:
    if call_no < 3:
    raise ConnectionError(f'第 {call_no} 次呼叫：伺服器暫時忙碌 (503)')
    return {'status': 'ok', 'temp': 24.5}

    def fetch_with_retry(max_retries: int = 3) -> dict:
    for attempt in range(1, max_retries + 1):
    try:
    return fake_fetch(attempt)
    except ConnectionError as err:
    wait_sec = 2 ** (attempt - 1)   # 指數退避：1s -> 2s -> 4s
    attempts_log.append(f'{err}（模擬等待 {wait_sec}s 重試）')
    if attempt == max_retries:
    raise
    return {}

    result = fetch_with_retry(max_retries=3)
    for msg in attempts_log:
    print('⚠️', msg)
    print('✅ 最終成功取得資料：', result)

# ============================================================
# P.10 安全解析真實巢狀 JSON：防禦性 .get() 與資料攤平 (parse_nested_json.py)
# ============================================================
def demo_p10():
    print("\n--- P.10: parse_nested_json.py ---")
    # 模擬真實 API 回傳的多層巢狀 JSON（常有缺欄位驚喜！）
    api_payload = {
    'city': 'Taichung',
    'sensors': [
    {'id': 'S1', 'metrics': {'temp': 26.4, 'humidity': 62}},
    {'id': 'S2', 'metrics': {}},    # 濕度與溫度感測器暫時漏報！
    ]
    }

    def extract_sensor_rows(payload: dict) -> list[dict]:
    city = payload.get('city', 'Unknown')
    cleaned = []
    for s in payload.get('sensors', []):
    m = s.get('metrics') or {}
    cleaned.append({
    'city': city,
    'id': s.get('id', 'N/A'),
    'temp': m.get('temp'),          # 缺漏安全回傳 None
    'humidity': m.get('humidity'),
    })
    return cleaned

    for row in extract_sensor_rows(api_payload):
    print(row)

# ============================================================
# P.13 測試技巧：把「連網抓取」與「JSON 解析」拆開，離線秒測！ (test_api_parser.py)
# ============================================================
def demo_p13():
    print("\n--- P.13: test_api_parser.py ---")
    # 秘訣：把「網路抓取」跟「純資料解析」拆成兩個函式，解析就能離線秒測！
    def parse_weather(data: dict) -> dict:
    cw = data.get('current_weather') or {}
    if 'temperature' not in cw:
    raise ValueError('API 回傳缺少 temperature 欄位')
    return {
    'temp_c': float(cw['temperature']),
    'is_hot': float(cw['temperature']) >= 30.0,
    }

    # === 單元測試：完全不連網，用假 JSON 0.01 秒驗收！ ===
    def test_parse_weather_normal():
    fake = {'current_weather': {'temperature': 31.5}}
    assert parse_weather(fake) == {'temp_c': 31.5, 'is_hot': True}

    def test_parse_weather_missing_field():
    try:
    parse_weather({'current_weather': {}})
    assert False
    except ValueError:
    pass

    for fn in [test_parse_weather_normal, test_parse_weather_missing_field]:
    fn()
    print(f'✅ PASS: {fn.__name__}')

# ============================================================
# P.16 追蹤測驗 ①：JSON 還原與防禦性 .get() (challenge.py)
# ============================================================
def demo_p16():
    print("\n--- P.16: challenge.py ---")
    import json
    raw = '{"city": "Taipei", "meta": null}'
    d = json.loads(raw)
    m = d.get('meta') or {}
    print(d['city'], m.get('temp', '無資料'))

# ============================================================
# P.17 觀念測驗 ②：網路程式與 CSV 編碼避雷 (challenge.py)
# ============================================================
def demo_p17():
    print("\n--- P.17: challenge.py ---")
    # 情境 A：呼叫外部天氣 API 時沒設定 timeout
    # 情境 B：匯出中文 CSV 讓 Windows Excel 直接雙擊開啟
    print('下列哪一個處理方式最正確？')

if __name__ == "__main__":
    demo_p04()
    demo_p05()
    demo_p06()
    demo_p08()
    demo_p09()
    demo_p10()
    demo_p13()
    demo_p16()
    demo_p17()
