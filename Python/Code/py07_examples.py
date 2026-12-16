"""
nLearn Python 課程 — Ch 07 完整程式碼範例集
章節：Ch 07：大型系統拆解實戰 — 迷你咖啡廳點餐、庫存與會員系統
說明：可直接於 VS Code、終端機或 Google Colab 中執行各段範例。
"""

# ============================================================
# P.09 子系統 A 實作：validator.py（解析＋合併＋庫存守門） (validator.py)
# ============================================================
def demo_p09():
    print("\n--- P.09: validator.py ---")
    def parse_order_lines(raw_text: str) -> dict[str, int]:
    """解析 '拿鐵x2, 司康x1' 並合併重複品項數量。"""
    items: dict[str, int] = {}
    for part in raw_text.split(','):
    part = part.strip()
    if not part:
    continue
    if 'x' not in part:
    raise ValueError(f'點單格式錯誤：{part}')
    name, qty_str = part.split('x', 1)
    name, qty = name.strip(), int(qty_str.strip())
    if qty <= 0:
    raise ValueError(f'數量須大於 0：{name}')
    items[name] = items.get(name, 0) + qty
    return items

    def check_menu_and_stock(items: dict[str, int], menu: dict, inventory: dict):
    for name, qty in items.items():
    if name not in menu:
    raise ValueError(f'菜單無此商品：{name}')
    if inventory.get(name, 0) < qty:
    raise ValueError(f'庫存不足：{name}（需 {qty}，剩 {inventory.get(name, 0)}）')

    def validate_order(raw_text: str, menu: dict, inventory: dict) -> dict[str, int]:
    items = parse_order_lines(raw_text)
    check_menu_and_stock(items, menu, inventory)
    return items

    menu = {'拿鐵': 120, '司康': 75}
    inv  = {'拿鐵': 5, '司康': 3}
    print('驗證通過：', validate_order('拿鐵x2, 司康x1, 拿鐵x1', menu, inv))

# ============================================================
# P.11 子系統 B 實作：pricing.py（三層純函式計價引擎） (pricing.py)
# ============================================================
def demo_p11():
    print("\n--- P.11: pricing.py ---")
    def calc_subtotal(items: dict[str, int], menu: dict[str, int]) -> int:
    return sum(menu[name] * qty for name, qty in items.items())

    def apply_coupon(subtotal: int, coupon: str) -> tuple[int, int]:
    if coupon == 'SAVE40' and subtotal >= 300:
    disc = 40
    elif coupon == 'VIP15':
    disc = round(subtotal * 0.15)
    else:
    disc = 0
    return disc, subtotal - disc

    def redeem_points(after_coupon: int, owned_pts: int, want_pts: int) -> tuple[int, int]:
    usable = max(0, min(want_pts, owned_pts, after_coupon // 2))
    return usable, after_coupon - usable

    def calculate_pricing(items: dict, menu: dict, coupon: str, owned_pts: int, want_pts: int) -> dict:
    sub = calc_subtotal(items, menu)
    c_disc, after_c = apply_coupon(sub, coupon)
    p_used, final_total = redeem_points(after_c, owned_pts, want_pts)
    return {
    'subtotal': sub, 'coupon_disc': c_disc,
    'points_used': p_used, 'final_total': final_total,
    'earned_points': final_total // 50,
    }

    menu = {'拿鐵': 120, '司康': 75}
    res = calculate_pricing({'拿鐵': 2, '司康': 2}, menu, 'SAVE40', owned_pts=80, want_pts=50)
    print('計價明細：', res)

# ============================================================
# P.13 子系統 C 實作：store_ops.py（庫存與點數集中核銷） (store_ops.py)
# ============================================================
def demo_p13():
    print("\n--- P.13: store_ops.py ---")
    def deduct_inventory(items: dict[str, int], inventory: dict[str, int]) -> None:
    for name, qty in items.items():
    inventory[name] -= qty

    def update_member_points(member: dict, used_pts: int, earned_pts: int) -> int:
    member['points'] = member['points'] - used_pts + earned_pts
    return member['points']

    def commit_transaction(items: dict, pricing: dict, inventory: dict, member: dict) -> int:
    deduct_inventory(items, inventory)
    return update_member_points(member, pricing['points_used'], pricing['earned_points'])

    inv = {'拿鐵': 5, '司康': 3}
    member = {'name': '宇軒', 'points': 80}
    pricing = {'points_used': 50, 'earned_points': 6}

    new_pts = commit_transaction({'拿鐵': 2, '司康': 2}, pricing, inv, member)
    print('更新後庫存：', inv)
    print('更新後點數：', new_pts, '| 會員資料：', member)

# ============================================================
# P.14 子系統 D 實作：reporter.py（收據排版與店長補貨日報） (reporter.py)
# ============================================================
def demo_p14():
    print("\n--- P.14: reporter.py ---")
    from collections import Counter

    def format_receipt(member_name: str, items: dict, menu: dict, pricing: dict, new_pts: int) -> str:
    lines = [f'=== 收據（會員：{member_name}）===']
    for name, qty in items.items():
    lines.append(f'  {name} x{qty} = {menu[name] * qty:,} 元')
    lines.append(f"  小計 {pricing['subtotal']} - 券折 {pricing['coupon_disc']} - 點折 {pricing['points_used']}")
    lines.append(f"  ▶ 實付：{pricing['final_total']:,} 元（最新點數：{new_pts}）")
    return '\n'.join(lines)

    def build_daily_summary(orders: list[dict], inventory: dict, low_limit: int = 3) -> str:
    total_rev = sum(o['pricing']['final_total'] for o in orders)
    sold = Counter()
    for o in orders:
    sold.update(o['items'])
    low_stock = [k for k, v in inventory.items() if v < low_limit]
    return (
    f'📊 今日完成 {len(orders)} 筆｜總營收 {total_rev:,} 元\n'
    f'🏆 熱銷排行：{sold.most_common(2)}\n'
    f'⚠️ 低庫存補貨警示：{low_stock or "目前充足"}'
    )

    menu = {'拿鐵': 120, '司康': 75}
    p = {'subtotal': 390, 'coupon_disc': 40, 'points_used': 50, 'final_total': 300}
    print(format_receipt('宇軒', {'拿鐵': 2, '司康': 2}, menu, p, 36))
    print(build_daily_summary([{'items': {'拿鐵': 2, '司康': 2}, 'pricing': p}], {'拿鐵': 3, '司康': 1}))

# ============================================================
# P.15 系統總裝：Level 0 主流程 run_checkout() 端對端運行！ (main_system.py)
# ============================================================
def demo_p15():
    print("\n--- P.15: main_system.py ---")
    from collections import Counter

    def parse_order_lines(raw_text):
    items = {}
    for p in raw_text.split(','):
    if p.strip():
    n, q = p.split('x', 1)
    n, q = n.strip(), int(q.strip())
    if q <= 0: raise ValueError('數量須大於 0')
    items[n] = items.get(n, 0) + q
    return items

    def validate_order(raw_text, menu, inv):
    items = parse_order_lines(raw_text)
    for n, q in items.items():
    if n not in menu: raise ValueError(f'無此商品：{n}')
    if inv.get(n, 0) < q: raise ValueError(f'庫存不足：{n}')
    return items

    def calculate_pricing(items, menu, coupon, owned_pts, want_pts):
    sub = sum(menu[n] * q for n, q in items.items())
    c_disc = 40 if (coupon == 'SAVE40' and sub >= 300) else (round(sub * 0.15) if coupon == 'VIP15' else 0)
    after_c = sub - c_disc
    p_used = max(0, min(want_pts, owned_pts, after_c // 2))
    final_total = after_c - p_used
    return {'subtotal': sub, 'coupon_disc': c_disc, 'points_used': p_used, 'final_total': final_total, 'earned_points': final_total // 50}

    def commit_transaction(items, pricing, inv, member):
    for n, q in items.items(): inv[n] -= q
    member['points'] = member['points'] - pricing['points_used'] + pricing['earned_points']
    return member['points']

    # === LEVEL 0 主控流程：短短 10 行優雅串起四大子系統！ ===
    def run_checkout(req, menu, inv, members, log):
    member = members[req['member_id']]
    items = validate_order(req['text'], menu, inv)            # A. 驗證
    pricing = calculate_pricing(items, menu, req['coupon'], member['points'], req['use_points'])  # B. 計價
    new_pts = commit_transaction(items, pricing, inv, member) # C. 核銷
    log.append({'items': items, 'pricing': pricing})          # D. 紀錄
    return f"✅ {member['name']} 實付 {pricing['final_total']} 元（點數剩 {new_pts}）"

    menu = {'拿鐵': 120, '司康': 75}
    inv  = {'拿鐵': 5, '司康': 3}
    members = {'M01': {'name': '宇軒', 'points': 80}}
    orders_log = []

    for req in [
    {'member_id': 'M01', 'text': '拿鐵x2, 司康x2', 'coupon': 'SAVE40', 'use_points': 50},
    {'member_id': 'M01', 'text': '拿鐵x1, 司康x2', 'coupon': '',       'use_points': 0},
    ]:
    try:
    print(run_checkout(req, menu, inv, members, orders_log))
    except ValueError as e:
    print('❌ 訂單攔截：', e)

    print('最終庫存（第 2 單未誤扣！）：', inv)

# ============================================================
# P.17 測試安全網：針對葉子函式撰寫邊界 assert 單元測試 (test_cafe.py)
# ============================================================
def demo_p17():
    print("\n--- P.17: test_cafe.py ---")
    def apply_coupon(sub, code):
    if code == 'SAVE40' and sub >= 300: return 40, sub - 40
    if code == 'VIP15': d = round(sub * 0.15); return d, sub - d
    return 0, sub

    def redeem_points(after_c, owned, want):
    used = max(0, min(want, owned, after_c // 2))
    return used, after_c - used

    # === 單元測試：針對每顆葉子函式測正常與邊界 ===
    assert apply_coupon(300, 'SAVE40') == (40, 260)   # 剛好滿 300 邊界
    assert apply_coupon(299, 'SAVE40') == (0, 299)    # 差 1 元未滿 300！
    assert apply_coupon(500, 'BAD_CODE') == (0, 500)  # 無效優惠碼不當機

    assert redeem_points(200, owned=500, want=500) == (100, 100)  # 觸發 50% 上限！
    assert redeem_points(200, owned=30,  want=80)  == (30, 170)   # 不可超出現有點數
    assert redeem_points(200, owned=50,  want=-10) == (0, 200)    # 負數防呆

    print('✅ 全部 6 項葉子函式自動驗證全數通過！')

# ============================================================
# P.20 系統規則追蹤 ①：折扣順序與 50% 點數上限 (challenge.py)
# ============================================================
def demo_p20():
    print("\n--- P.20: challenge.py ---")
    sub = 360
    # 規則：先套 SAVE40（滿 300 折 40），再折點數（上限為券後金額 50%）
    after_c = sub - (40 if sub >= 300 else 0)
    owned, want = 200, 200
    used = max(0, min(want, owned, after_c // 2))
    final_total = after_c - used
    earned = final_total // 50
    print(used, final_total, earned)

# ============================================================
# P.21 架構設計判斷 ②：為什麼必須先合併重複品項再查庫存？ (challenge.py)
# ============================================================
def demo_p21():
    print("\n--- P.21: challenge.py ---")
    inv = {'拿鐵': 2}
    raw = '拿鐵x2, 拿鐵x1'
    # 寫法甲：邊拆邊查（不合併）
    # 寫法乙：先合併成 {'拿鐵': 3} 再一次查庫存
    items = {}
    for p in raw.split(','):
    n, q = p.split('x')
    items[n.strip()] = items.get(n.strip(), 0) + int(q)
    ok = all(inv.get(n, 0) >= q for n, q in items.items())
    print(items, ok)

if __name__ == "__main__":
    demo_p09()
    demo_p11()
    demo_p13()
    demo_p14()
    demo_p15()
    demo_p17()
    demo_p20()
    demo_p21()
