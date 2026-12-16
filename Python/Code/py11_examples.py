"""
nLearn Python 課程 — Ch 11 完整程式碼範例集
章節：Ch 11：科學運算與資料視覺化（NumPy / Pandas / Matplotlib）
說明：可直接於 VS Code、終端機或 Google Colab 中執行各段範例。
"""

# ============================================================
# P.04 NumPy 入門：ndarray、shape 與一行向量化運算 (numpy_basics.py)
# ============================================================
def demo_p04():
    print("\n--- P.04: numpy_basics.py ---")
    import numpy as np

    # 1. 建立感測器溫度陣列（攝氏）
    celsius = np.array([22.0, 25.5, 28.0, 31.5, 24.0])
    print('形狀與型態：', celsius.shape, celsius.dtype)

    # 2. 向量化運算：免寫 for 迴圈，整排一次轉成華氏！
    fahrenheit = celsius * 1.8 + 32
    print('華氏溫度：', np.round(fahrenheit, 1))

    # 3. 常用統計函數一行搞定
    print(f'平均 {celsius.mean():.1f}°C | 最大 {celsius.max()}°C | 標準差 {celsius.std():.2f}')

# ============================================================
# P.05 NumPy 神技：布林遮罩（Boolean Mask）一秒濾掉雜訊數據 (numpy_mask.py)
# ============================================================
def demo_p05():
    print("\n--- P.05: numpy_mask.py ---")
    import numpy as np

    voltages = np.array([3.28, 3.31, 4.85, 3.29, 0.12, 3.30])

    # 1. 布林遮罩（Boolean Mask）：找出正常範圍 3.0V ~ 3.6V 的讀數！
    # 注意：NumPy 多條件必須用 &（且）與 |（或），並加括號！
    is_ok = (voltages >= 3.0) & (voltages <= 3.6)
    clean_v = voltages[is_ok]
    print('遮罩：', is_ok)
    print('乾淨讀數：', clean_v, '| 異常筆數：', (~is_ok).sum())

    # 2. 二維矩陣與 axis 統計（2 天 x 2 品項銷量）
    sales = np.array([[80, 90], [70, 100]])
    print('各品項平均 (axis=0)：', sales.mean(axis=0))
    print('每日平均   (axis=1)：', sales.mean(axis=1))

# ============================================================
# P.07 Pandas DataFrame 入門：用程式碼駕馭十萬列超級試算表 (pandas_basics.py)
# ============================================================
def demo_p07():
    print("\n--- P.07: pandas_basics.py ---")
    import pandas as pd

    # 建立（或用 pd.read_csv('orders.csv') 讀入）咖啡廳銷售表 DataFrame
    df = pd.DataFrame({
    'day':   ['週一', '週一', '週二', '週二', '週三'],
    'item':  ['拿鐵', '司康', '拿鐵', '美式', '司康'],
    'price': [120,   75,    120,   90,    75],
    'qty':   [4,     6,     5,     3,     4],
    })

    # 新增計算欄位：一行整欄自動相乘！
    df['revenue'] = df['price'] * df['qty']
    print(df)
    print('\n總營收：', df['revenue'].sum(), '元 | 平均單筆：', df['revenue'].mean(), '元')

# ============================================================
# P.08 Pandas 資料清洗：秒速抓缺值 fillna() 與多條件篩選 (pandas_clean.py)
# ============================================================
def demo_p08():
    print("\n--- P.08: pandas_clean.py ---")
    import pandas as pd

    df = pd.DataFrame({
    'sensor': ['S1', 'S2', 'S3', 'S4'],
    'temp':   [25.0, None, 33.5, 27.0],
    'zone':   ['北區', '南區', '北區', '南區'],
    })

    # 1. 檢查缺值並用該欄中位數安全補齊（不改壞原表）
    print('各欄缺值數：', df.isna().sum().to_dict())
    df['temp'] = df['temp'].fillna(df['temp'].median())

    # 2. 條件篩選：找出「北區 且 溫度 >= 26」的異常感測器
    hot_north = df[(df['zone'] == '北區') & (df['temp'] >= 26)]
    print('\n篩選結果：')
    print(hot_north)

# ============================================================
# P.09 Pandas 殺手級招式：groupby() 五行做出樞紐分析報表 (pandas_groupby.py)
# ============================================================
def demo_p09():
    print("\n--- P.09: pandas_groupby.py ---")
    import pandas as pd

    df = pd.DataFrame({
    'item':    ['拿鐵', '司康', '拿鐵', '美式', '司康'],
    'qty':     [4,     6,     5,     3,     4],
    'revenue': [480,   450,   600,   270,   300],
    })

    # ⭐ 殺手級招式：groupby() 分組聚合 ＋ 依營收由高到低排行！
    summary = (
    df.groupby('item', as_index=False)
    .agg(total_qty=('qty', 'sum'), total_rev=('revenue', 'sum'))
    .sort_values('total_rev', ascending=False)
    )
    print(summary.to_string(index=False))

# ============================================================
# P.10 Matplotlib 視覺化 ①：畫出實驗報告等級的高解析度趨勢圖 (plot_revenue.py)
# ============================================================
def demo_p10():
    print("\n--- P.10: plot_revenue.py ---")
    import matplotlib.pyplot as plt

    # 設定繁體中文字型（macOS: PingFang TC / Windows: Microsoft JhengHei）
    plt.rcParams['font.sans-serif'] = ['PingFang TC', 'Microsoft JhengHei', 'DejaVu Sans']
    plt.rcParams['axes.unicode_minus'] = False   # 讓負號正常顯示！

    days = ['週一', '週二', '週三', '週四', '週五']
    rev  = [930, 870, 1120, 1050, 1480]

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(days, rev, marker='o', linewidth=2.5, color='#0f766e', label='每日營收')
    ax.set_title('本週咖啡廳每日營收趨勢', fontsize=14, fontweight='bold')
    ax.set_xlabel('星期')
    ax.set_ylabel('營收（新台幣）')
    ax.grid(True, linestyle='--', alpha=0.4)
    ax.legend()
    fig.tight_layout()
    fig.savefig('weekly_revenue.png', dpi=300)   # 300 DPI 高解析度直接放報告！
    print('✅ 已輸出高解析度圖表：weekly_revenue.png (300 DPI)')

# ============================================================
# P.11 Matplotlib 視覺化 ②：選對圖表類型與 subplots 並排儀表板 (plot_subplots.py)
# ============================================================
def demo_p11():
    print("\n--- P.11: plot_subplots.py ---")
    import matplotlib.pyplot as plt

    items = ['拿鐵', '司康', '美式']
    revs  = [1080, 750, 270]
    temps = [22, 25, 28, 31, 34]
    iced_cups = [18, 26, 35, 48, 55]

    # 一次建立 1 列 2 欄並排子圖（左：長條圖，右：散佈圖）
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

    ax1.bar(items, revs, color=['#0f766e', '#4f46e5', '#d97706'])
    ax1.set_title('各商品營收排行（長條圖）')
    ax1.set_ylabel('新台幣')

    ax2.scatter(temps, iced_cups, s=80, color='#dc2626')
    ax2.set_title('氣溫 vs 冰飲銷量（散佈圖）')
    ax2.set_xlabel('氣溫 (°C)')
    ax2.set_ylabel('冰飲杯數')

    fig.tight_layout()
    fig.savefig('cafe_dashboard.png', dpi=300)
    print('✅ 已輸出雙圖並排儀表板：cafe_dashboard.png')

# ============================================================
# P.16 概念追蹤測驗 ①：NumPy 向量化與 axis=0 vs axis=1 (challenge.py)
# ============================================================
def demo_p16():
    print("\n--- P.16: challenge.py ---")
    import numpy as np
    a = np.array([[10, 20],
    [30, 40]])
    print(a.sum(axis=0), a.sum(axis=1))

# ============================================================
# P.17 概念追蹤測驗 ②：Pandas 多條件布林遮罩寫法 (challenge.py)
# ============================================================
def demo_p17():
    print("\n--- P.17: challenge.py ---")
    # 目標：從 DataFrame df 篩選出「price >= 100 且 qty >= 2」的列
    # 哪一行才是 Pandas 正確的向量化篩選寫法？
    print('選出不會噴 ValueError 的正確寫法！')

if __name__ == "__main__":
    demo_p04()
    demo_p05()
    demo_p07()
    demo_p08()
    demo_p09()
    demo_p10()
    demo_p11()
    demo_p16()
    demo_p17()
