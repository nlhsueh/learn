"""
nLearn Python 課程 — Ch 06 完整程式碼範例集
章節：Ch 06：綜合實戰 — 用 Python 拆解並解決複雜問題
說明：可直接於 VS Code、終端機或 Google Colab 中執行各段範例。
"""

# ============================================================
# P.06 題目 01 實作：報名表單清洗與統計（點逐步追蹤觀察分流） (clean_signups.py)
# ============================================================
def demo_p06():
    print("\n--- P.06: clean_signups.py ---")
    from collections import Counter

    raw_rows = [
    '  Alice , alice@mail.com , 行銷部 ',
    'BOB, bob@mail.com, 設計部',
    'alice, ALICE@MAIL.COM, 行銷部',
    '  , missing@mail.com, 財務部',
    ]

    def clean_signups(rows):
    seen_emails = set()
    valid, errors = [], []
    for idx, line in enumerate(rows, start=1):
    name, email, dept = [p.strip() for p in line.split(',')]
    email = email.lower()
    if not name or '@' not in email:
    errors.append((idx, '欄位缺漏或 Email 格式錯誤'))
    continue
    if email in seen_emails:
    continue
    seen_emails.add(email)
    valid.append({'name': name.title(), 'email': email, 'dept': dept})
    return valid, errors

    ok_list, bad_list = clean_signups(raw_rows)
    dept_stats = dict(Counter(u['dept'] for u in ok_list))
    print('有效人數：', len(ok_list), '| 異常：', len(bad_list))
    print('異常明細：', bad_list)
    print('部門統計：', dept_stats)

# ============================================================
# P.09 題目 02 實作：顧客評論情緒快篩與負評預警 (review_triage.py)
# ============================================================
def demo_p09():
    print("\n--- P.09: review_triage.py ---")
    WEIGHTS = {'好用': 2, '快速': 1, '推薦': 2, '卡頓': -2, '太慢': -2, '破損': -3}

    reviews = [
    '出貨快速，商品很好用，大推薦！',
    '寄來時外盒破損，客服回覆又太慢',
    '包裝普通，目前使用還算順手',
    ]

    def score_review(text: str, weights: dict[str, int]) -> tuple[int, str]:
    score = sum(w for kw, w in weights.items() if kw in text)
    if score >= 2:
    return score, '正面好評'
    if score <= -2:
    return score, '⚠️ 優先負評'
    return score, '中性回饋'

    urgent = []
    for r in reviews:
    sc, label = score_review(r, WEIGHTS)
    print(f'[{label} | {sc:+d}分] {r}')
    if sc <= -2:
    urgent.append(r)

    print('需客服優先處理筆數：', len(urgent))

# ============================================================
# P.12 題目 03 實作：旅遊智慧分帳演算法（雙指標實戰） (split_bills.py)
# ============================================================
def demo_p12():
    print("\n--- P.12: split_bills.py ---")
    paid = {'小美': 1200, '阿明': 400, '宇軒': 0, '雅婷': 800}

    def settle_debts(paid_map: dict[str, int]):
    n = len(paid_map)
    if n == 0:
    return []
    base, rem = divmod(sum(paid_map.values()), n)
    creditors, debtors = [], []
    for idx, (user, amt) in enumerate(paid_map.items()):
    share = base + (1 if idx < rem else 0)
    diff = amt - share
    if diff > 0:
    creditors.append([user, diff])
    elif diff < 0:
    debtors.append([user, -diff])

    transfers = []
    i = j = 0
    while i < len(debtors) and j < len(creditors):
    give = min(debtors[i][1], creditors[j][1])
    transfers.append((debtors[i][0], creditors[j][0], give))
    debtors[i][1] -= give
    creditors[j][1] -= give
    if debtors[i][1] == 0:
    i += 1
    if creditors[j][1] == 0:
    j += 1
    return transfers

    for payer, receiver, money in settle_debts(paid):
    print(f'{payer} 轉給 {receiver} -> {money} 元')

# ============================================================
# P.15 題目 04 實作：會議撞期合併與共同空檔搜尋 (schedule_helper.py)
# ============================================================
def demo_p15():
    print("\n--- P.15: schedule_helper.py ---")
    meetings = [(14, 16), (9, 11), (10, 12), (15, 17)]

    def merge_busy(slots):
    if not slots:
    return [], []
    ordered = sorted(slots)
    merged, conflicts = [ordered[0]], []
    for start, end in ordered[1:]:
    ps, pe = merged[-1]
    if start < pe:
    conflicts.append(((ps, pe), (start, end)))
    merged[-1] = (ps, max(pe, end))
    else:
    merged.append((start, end))
    return merged, conflicts

    def find_free(busy, day_start=9, day_end=18):
    free, cursor = [], day_start
    for start, end in busy:
    if start > cursor:
    free.append((cursor, start))
    cursor = max(cursor, end)
    if cursor < day_end:
    free.append((cursor, day_end))
    return free

    busy, clashes = merge_busy(meetings)
    free = find_free(busy, 9, 18)
    print('撞期組數：', len(clashes), clashes)
    print('合併忙碌：', busy)
    print('今日空檔：', [f'{s}:00-{e}:00' for s, e in free])

# ============================================================
# P.18 題目 05 實作：迷你品味推薦引擎與 assert 自動測試 (recommender.py)
# ============================================================
def demo_p18():
    print("\n--- P.18: recommender.py ---")
    likes = {
    '宇軒': {'沙丘', '星際效應', '全面啟動'},
    '小美': {'沙丘', '星際效應', '天能', '奧本海默'},
    '阿明': {'灌籃高手', '排球少年'},
    }

    def jaccard(a: set, b: set) -> float:
    union = a | b
    return len(a & b) / len(union) if union else 0.0

    def recommend(target: str, data: dict[str, set[str]]):
    my_set = data[target]
    best_user, best_sim = None, -1.0
    for user, other_set in data.items():
    if user == target:
    continue
    sim = jaccard(my_set, other_set)
    if sim > best_sim:
    best_user, best_sim = user, sim
    picks = sorted(data[best_user] - my_set)
    return best_user, round(best_sim, 2), picks

    assert jaccard({'A', 'B'}, {'A', 'B'}) == 1.0
    assert jaccard({'A'}, {'B'}) == 0.0
    assert jaccard(set(), set()) == 0.0

    partner, score, recs = recommend('宇軒', likes)
    print(f'最像宇軒的影迷：{partner}（相似度 {score}）')
    print('推薦你接下來看：', recs)

# ============================================================
# P.21 單元測試實作：針對每一個函式撰寫 test_xxx() 自動驗收 (test_ch06_units.py)
# ============================================================
def demo_p21():
    print("\n--- P.21: test_ch06_units.py ---")
    def score_review(text: str, weights: dict) -> tuple[int, str]:
    sc = sum(w for kw, w in weights.items() if kw in text)
    if sc >= 2: return sc, '好評'
    if sc <= -2: return sc, '負評'
    return sc, '中性'

    def merge_busy(slots):
    if not slots: return []
    ordered = sorted(slots)
    merged = [ordered[0]]
    for s, e in ordered[1:]:
    ps, pe = merged[-1]
    if s < pe: merged[-1] = (ps, max(pe, e))
    else: merged.append((s, e))
    return merged

    # === 針對每一個函式撰寫獨立的 test_xxx() 單元測試（3A 模式）===
    def test_score_review():
    w = {'好用': 2, '破損': -3}
    assert score_review('很好用', w) == (2, '好評')     # 門檻邊界 +2
    assert score_review('外盒破損', w) == (-3, '負評')   # 負評案例
    assert score_review('', w) == (0, '中性')           # 空字串邊界

    def test_merge_busy():
    assert merge_busy([(10, 12), (9, 11)]) == [(9, 12)]           # 亂序重疊
    assert merge_busy([(9, 11), (11, 13)]) == [(9, 11), (11, 13)] # 剛好接軌
    assert merge_busy([(9, 15), (10, 12)]) == [(9, 15)]           # 長包短！
    assert merge_busy([]) == []                                   # 空清單

    # 依序執行所有單元測試函式（實務上可用 pytest 一鍵自動掃描所有 test_*！）
    for fn in [test_score_review, test_merge_busy]:
    fn()
    print(f'✅ PASS: {fn.__name__}')

# ============================================================
# P.24 實戰追蹤測驗 ①：資料清洗順序與區間接軌邊界 (challenge.py)
# ============================================================
def demo_p24():
    print("\n--- P.24: challenge.py ---")
    raw = [' Apple', 'apple ', 'APPLE']
    a = {x.strip().lower() for x in raw}
    slots = [(9, 11), (11, 13), (12, 15)]
    merged = [slots[0]]
    for s, e in slots[1:]:
    ps, pe = merged[-1]
    if s < pe:
    merged[-1] = (ps, max(pe, e))
    else:
    merged.append((s, e))
    print(len(a), merged)

# ============================================================
# P.25 實戰追蹤測驗 ②：Jaccard 相似度與推薦差集 (challenge.py)
# ============================================================
def demo_p25():
    print("\n--- P.25: challenge.py ---")
    me = {'茶', '咖啡', '蛋糕'}
    friend = {'咖啡', '蛋糕', '餅乾', '布丁'}
    sim = len(me & friend) / len(me | friend)
    recs = sorted(friend - me)
    print(round(sim, 2), recs)

if __name__ == "__main__":
    demo_p06()
    demo_p09()
    demo_p12()
    demo_p15()
    demo_p18()
    demo_p21()
    demo_p24()
    demo_p25()
