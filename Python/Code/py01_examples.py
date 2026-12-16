"""
nLearn Python 課程 — Ch 01 完整程式碼範例集
章節：Ch 01：導論、AI 時代的程式思維與 Python 開發環境
說明：可直接於 VS Code、終端機或 Google Colab 中執行各段範例。
"""

# ============================================================
# P.05 自然語言充滿歧義：程式碼才是可驗證的精確契約 (discount_contract.py)
# ============================================================
def demo_p05():
    print("\n--- P.05: discount_contract.py ---")
    def calc_total(amount: int) -> int:
    """精確契約：滿 1000（含）打九折，採標準四捨五入，禁止負數"""
    if amount < 0:
    raise ValueError('金額不可為負數')
    if amount >= 1000:
    return int(amount * 0.9 + 0.5)  # 明確定義半數進位
    return amount

    assert calc_total(999) == 999
    assert calc_total(1000) == 900
    assert calc_total(1005) == 905  # 904.5 -> 905
    print('所有邊界契約驗證通過！✅')

# ============================================================
# P.06 Python 的由來與哲學：《The Zen of Python》 (zen_demo.py)
# ============================================================
def demo_p06():
    print("\n--- P.06: zen_demo.py ---")
    import this  # 印出《The Zen of Python》完整 19 條哲學

    # 體驗 Python 哲學核心三句：
    zen_core = [
    '1. Beautiful is better than ugly.',
    '2. Explicit is better than implicit.',
    '3. Flat is better than nested.',
    '4. Readability counts.',
    ]
    for line in zen_core:
    print(line)

# ============================================================
# P.07 Python 四大核心語言特色：直譯、動態強型別與膠水語言 (python_traits.py)
# ============================================================
def demo_p07():
    print("\n--- P.07: python_traits.py ---")
    # 1. 動態型別：變數名稱只是「標籤」，可指向不同型別物件
    x = 42
    print(type(x).__name__, '->', x)
    x = 'Python 3.12'
    print(type(x).__name__, '->', x)

    # 2. 強型別：拒絕模糊的隱性轉型（不像 JS 會把 '10'+5 變成 '105'）
    try:
    result = '10' + 5
    except TypeError as e:
    print('強型別攔截錯誤：', e)

# ============================================================
# P.11 線上環境實戰 ①：Google Colab（零安裝＋免費 GPU） (colab_quickstart.ipynb)
# ============================================================
# [終端機 / Colab 環境指令參考]
# # [Cell 1] 檢查 Python 版本與硬體環境（Colab 內可用 ! 執行系統指令）
# import sys, platform
# print('Python:', sys.version.split()[0], '| OS:', platform.system())
# 
# # [Cell 2] 掛載 Google Drive，避免重啟後檔案消失
# # from google.colab import drive
# # drive.mount('/content/drive')
# 
# # [Cell 3] 互動格最大優勢：分段實驗並即時檢視結果
# scores = [88, 92, 79, 95]
# avg = sum(scores) / len(scores)
# print(f'班級平均：{avg:.1f} 分（共 {len(scores)} 筆）')

# ============================================================
# P.14 地端專業配置 ②：虛擬環境（venv / uv）終結依賴地獄 (env_workflow.sh)
# ============================================================
# [終端機 / Colab 環境指令參考]
# # 方案 A：內建標準 venv + pip
# python3 -m venv .venv          # 建虛擬環境
# source .venv/bin/activate      # 啟動環境
# pip install requests pytest    # 隔離安裝
# pip freeze > requirements.txt  # 匯出清單
# # 方案 B：現代極速工具 uv（推薦）
# uv init my-app && cd my-app    # 初始化專案
# uv add fastapi pytest          # 自動建環境並鎖版
# uv run python main.py          # 免 activate 直接跑

# ============================================================
# P.17 善用 AI 學 Python ②：模糊提問 vs. 精準規格 Prompt 實戰 (prompt_spec_result.py)
# ============================================================
def demo_p17():
    print("\n--- P.17: prompt_spec_result.py ---")
    # 精準 Prompt 產出範例：含 Type Hints、Guard Clause 與邊界驗證
    def safe_average(scores: list[float]) -> float:
    """計算有效分數平均（0~100）；空清單或超界值主動拋出 ValueError"""
    if not scores:
    raise ValueError('分數清單不可為空')
    if any(not (0 <= s <= 100) for s in scores):
    raise ValueError('分數必須介於 0 到 100 之間')
    return round(sum(scores) / len(scores), 2)

    assert safe_average([80, 90, 95]) == 88.33
    try:
    safe_average([])  # 測試空清單邊界
    except ValueError as err:
    print('邊界防護成功攔截：', err)

# ============================================================
# P.22 AI 產出程式碼安全與品質審查實戰 (ai_review_quiz.py)
# ============================================================
def demo_p22():
    print("\n--- P.22: ai_review_quiz.py ---")
    # 某位同學請 AI 幫忙寫的「簡易成績公式計算器」
    def eval_formula(user_expr: str) -> float:
    # AI 註解：直接用 eval 算最快最方便！
    return float(eval(user_expr))

    print(eval_formula('80 * 0.4 + 90 * 0.6'))

if __name__ == "__main__":
    demo_p05()
    demo_p06()
    demo_p07()
    demo_p17()
    demo_p22()
