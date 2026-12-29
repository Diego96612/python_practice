# 飲料店點餐系統：A 只改 A 區、B 只改 B 區，其他地方不要動。執行：python drink_shop.py
MENU = {"紅茶": 30, "綠茶": 30, "奶茶": 45, "珍珠奶茶": 55}
# ===== A 區開始（只有 A 改） =====
def add_to_cart(cart, name, qty):
    # 是購物車已經有的
    # name是這次想要增加的
    # qty是這次想要新增的商品地數量
    """品名不在 MENU → 回傳「沒有這個品項」；qty 不在 1～10 → 回傳「數量要 1～10 杯」；
    否則用 for 把 name 加進 cart 共 qty 次，回傳「已加入 {name} x {qty}」"""
    if 0 < qty < 11:
        if name not in MENU:
            return "沒有這個品項" 
        else:
            for i in range(qty):
                cart.append(name)
            return f"已加入 {name} x {qty}杯"
    else:
        return "數量要 1～10 杯"
def remove_item(cart, name):
    """用 while 把 cart 裡所有的 name 刪掉，回傳「刪掉 {幾} 杯 {name}」"""
    if name in cart:
        a = cart.count(name)
        b = cart.count(name)
        while a != 0:
            cart.remove(name)
            a -= 1
        return f"刪掉 {b} 杯 {name}"
    else:
        return "輸入的品項未購買"
# ===== B 區開始（只有 B 改） =====
def checkout(cart):
    """用 for 到 MENU 查價加總；滿 500 打 8 折、滿 300 打 9 折，其他不打折（無條件捨去），回傳金額 int"""
    pass  # TODO

def redeem_points(points):
    """用 while 每 10 點換 1 杯，回傳 (換到的杯數, 剩下的點數)"""
    pass  # TODO
# ===== B 區結束 =====

def main():
    cart, points = [], 0  # 購物車每杯存一個品名，例如 ["紅茶", "紅茶"]；每買一杯集 1 點
    while True:
        choice = input("\n1 點飲料(A)  2 刪除(A)  3 結帳(B)  4 集點換杯(B)  0 離開：")
        if choice == "1":
            name, qty = input("品名："), input("杯數：")
            r = add_to_cart(cart, name, int(qty)) if qty.isdigit() else "杯數要是數字"
        elif choice == "2":
            r = remove_item(cart, input("品名："))
        elif choice == "3":
            r = checkout(cart)
            if r is not None:
                points, r = points + len(cart), f"應付 {r} 元，集點 +{len(cart)}，共 {points + len(cart)} 點"
                cart.clear()
        elif choice == "4":
            r = redeem_points(points)
            if r is not None:
                points, r = r[1], f"換到 {r[0]} 杯，剩 {r[1]} 點"
        elif choice == "0":
            break
        else:
            r = "沒有這個選項"
        print("（尚未完成）" if r is None else r, "｜購物車：", cart)

if __name__ == "__main__":
    main()
