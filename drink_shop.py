"""
飲料店點餐系統：Python 雙人協作練習（單一檔案版）

執行程式：      python drink_shop.py
檢查 A 的功能： python drink_shop.py test a
檢查 B 的功能： python drink_shop.py test b
全部檢查：      python drink_shop.py test

分工規則：
- A 只改「A 區」裡的函式內容，B 只改「B 區」裡的函式內容。
- 兩區以外的地方（菜單、主選單、自我檢查）兩人都不要改。
- 只要各改各的區，合併分支時 git 會自動把兩邊合在一起，不會衝突。
- 函式只用參數、用 return 回傳結果，不要在函式裡用 input() 或 print()。
"""

import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

# 菜單：key 是品名，value 是價格（元）。兩人都不要改。
MENU = {
    "紅茶": 30,
    "綠茶": 30,
    "奶茶": 45,
    "珍珠奶茶": 55,
    "檸檬綠": 50,
    "冬瓜檸檬": 50,
}


# ==================== A 區開始：點餐功能（只有 A 改這一區） ====================


def show_menu(menu):
    """
    把菜單整理成一行一行的文字，放進 list 回傳。

    參數：menu (dict)，例如 {"紅茶": 30, "奶茶": 45}
    回傳：list，例如 ["1. 紅茶 30 元", "2. 奶茶 45 元"]；菜單是空的就回傳 []
    提示：用 for 迴圈走過 menu.items()，編號從 1 開始（可以用 enumerate）。
    """
    # TODO：建立一個空 list，用 for 迴圈把每一行加進去，最後 return
    pass


def add_to_cart(cart, menu, name, qty):
    """
    把飲料加進購物車，回傳一句結果訊息。

    參數：cart (list) 購物車，每一杯存一個品名；menu (dict) 菜單；
          name (str) 品名；qty (int) 杯數
    回傳（str），依下面順序判斷：
        1. 品名不在菜單裡 → "沒有這個品項：{name}"，購物車不變
        2. 杯數小於 1 或大於 10 → "數量要介於 1 到 10 杯"，購物車不變
        3. 其他 → 把 name 加進 cart 共 qty 次，回傳 "已加入 {name} x {qty}"
    提示：用 if / elif / else 判斷，用 for 迴圈 append 指定次數。
          直接修改傳進來的 cart，不要建立新的 list。
    """
    # TODO
    pass


def remove_item(cart, name):
    """
    把購物車裡「所有」叫做 name 的飲料刪掉，回傳刪了幾杯。

    範例：cart = ["紅茶", "奶茶", "紅茶"]
          remove_item(cart, "紅茶") → 回傳 2，cart 變成 ["奶茶"]
          購物車裡沒有這個品項就回傳 0
    提示：用 while 迴圈：只要 name 還在 cart 裡，就 remove 一次並計數。
    """
    # TODO
    pass


def count_cups(cart):
    """
    統計購物車裡每種飲料各幾杯，用 dict 回傳。

    範例：count_cups(["紅茶", "奶茶", "紅茶"]) → {"紅茶": 2, "奶茶": 1}
          順序照品名第一次出現的順序；購物車是空的就回傳 {}
    提示：用 for 迴圈走過 cart，用 if / else 判斷這個品名是不是已經在 dict 裡。
    """
    # TODO
    pass


# ==================== A 區結束 ====================


# ==================== B 區開始：結帳功能（只有 B 改這一區） ====================


def calc_total(cart, menu):
    """
    計算購物車的總金額（還沒打折）。

    範例：calc_total(["紅茶", "奶茶", "紅茶"], {"紅茶": 30, "奶茶": 45}) → 105
          購物車是空的就回傳 0
    提示：用 for 迴圈走過 cart，到 menu 查每一杯的價格再加起來。
    """
    # TODO
    pass


def apply_discount(total):
    """
    依滿額規則打折，回傳折扣後要付的金額（int）。

    規則：滿 500 元（含）打 8 折；滿 300 元（含）打 9 折；其他不打折。
          小數一律無條件捨去，例如 499 打 9 折是 449。
    提示：用 if / elif / else，先判斷 500 再判斷 300。
          用整數運算避免小數：total * 8 // 10
    """
    # TODO
    pass


def redeem_points(points):
    """
    集點換杯：每 10 點換 1 杯免費飲料，能換多少就換多少。

    回傳：tuple (換到的杯數, 剩下的點數)
    範例：redeem_points(25) → (2, 5)；redeem_points(9) → (0, 9)
    提示：用 while 迴圈：點數還有 10 點以上，就扣 10 點、杯數加 1。
          （這題故意要用 while 練習，不要用 // 和 % 直接算。）
    """
    # TODO
    pass


def best_seller(cart):
    """
    找出賣最多杯的飲料品名。

    範例：best_seller(["紅茶", "奶茶", "奶茶"]) → "奶茶"
          清單是空的就回傳 ""（空字串）
          杯數一樣多時，回傳最早出現在清單裡的那一個
    提示：先用 for 迴圈把每種飲料的杯數統計到一個 dict，
          再用 for 迴圈走過 dict，找出杯數最大的品名。
          比較時用「大於」不要用「大於等於」，就會保留先出現的那一個。
    """
    # TODO
    pass


# ==================== B 區結束 ====================


# ==================== 以下是主選單（公版已寫好，兩人都不要改） ====================

NOT_DONE = "（這個功能尚未完成）"


def ask_int(prompt):
    """讀一個整數，輸入的不是數字就回傳 None。"""
    text = input(prompt).strip()
    if text.isdigit():
        return int(text)
    return None


def print_main_menu():
    print()
    print("===== 飲料店點餐系統 =====")
    print("1. 看菜單（A）")
    print("2. 點飲料（A）")
    print("3. 刪除品項（A）")
    print("4. 查看購物車（A）")
    print("5. 結帳（B）")
    print("6. 集點換杯（B）")
    print("7. 今日人氣王（B）")
    print("0. 離開")


def main():
    cart = []    # 購物車：每一杯飲料存一個品名，例如 ["紅茶", "紅茶", "奶茶"]
    sold = []    # 今天已經結帳賣出的所有飲料
    points = 0   # 集點：每買一杯得 1 點

    while True:
        print_main_menu()
        choice = input("請選擇功能：").strip()

        if choice == "1":
            lines = show_menu(MENU)
            if lines is None:
                print(NOT_DONE)
            else:
                for line in lines:
                    print(line)

        elif choice == "2":
            name = input("要點哪一種飲料？").strip()
            qty = ask_int("要幾杯？")
            if qty is None:
                print("杯數請輸入數字")
                continue
            message = add_to_cart(cart, MENU, name, qty)
            print(NOT_DONE if message is None else message)

        elif choice == "3":
            name = input("要刪除哪一種飲料？").strip()
            removed = remove_item(cart, name)
            if removed is None:
                print(NOT_DONE)
            else:
                print(f"已刪除 {name}，共 {removed} 杯")

        elif choice == "4":
            if not cart:
                print("購物車是空的")
                continue
            counts = count_cups(cart)
            if counts is None:
                print(NOT_DONE)
            else:
                for name, qty in counts.items():
                    print(f"{name} x {qty}")

        elif choice == "5":
            if not cart:
                print("購物車是空的，沒有東西可以結帳")
                continue
            total = calc_total(cart, MENU)
            if total is None:
                print(NOT_DONE)
                continue
            pay = apply_discount(total)
            if pay is None:
                print(NOT_DONE)
                continue
            gained = len(cart)
            points += gained
            sold.extend(cart)
            cart.clear()
            print(f"原價 {total} 元，折扣後要付 {pay} 元")
            print(f"這次獲得 {gained} 點，目前共 {points} 點")

        elif choice == "6":
            result = redeem_points(points)
            if result is None:
                print(NOT_DONE)
                continue
            free_cups, left = result
            if free_cups == 0:
                print(f"目前 {points} 點，還不夠換（10 點換 1 杯）")
            else:
                print(f"用 {points - left} 點換了 {free_cups} 杯免費飲料，剩下 {left} 點")
                points = left

        elif choice == "7":
            if not sold:
                print("今天還沒有賣出任何飲料")
                continue
            top = best_seller(sold)
            if top is None:
                print(NOT_DONE)
            else:
                print(f"今日人氣王：{top}")

        elif choice == "0":
            print("謝謝光臨，掰掰！")
            break

        else:
            print("沒有這個選項，請重新輸入")


# ==================== 以下是自我檢查（公版已寫好，兩人都不要改） ====================

TEST_MENU = {"紅茶": 30, "奶茶": 45, "珍珠奶茶": 55}


class TestA_ShowMenu(unittest.TestCase):
    def test_每一行的格式(self):
        self.assertEqual(
            show_menu(TEST_MENU),
            ["1. 紅茶 30 元", "2. 奶茶 45 元", "3. 珍珠奶茶 55 元"],
        )

    def test_空菜單回傳空list(self):
        self.assertEqual(show_menu({}), [])


class TestA_AddToCart(unittest.TestCase):
    def test_成功加入(self):
        cart = []
        self.assertEqual(add_to_cart(cart, TEST_MENU, "奶茶", 2), "已加入 奶茶 x 2")
        self.assertEqual(cart, ["奶茶", "奶茶"])

    def test_接在原本的購物車後面(self):
        cart = ["紅茶"]
        add_to_cart(cart, TEST_MENU, "奶茶", 1)
        self.assertEqual(cart, ["紅茶", "奶茶"])

    def test_沒有這個品項(self):
        cart = []
        self.assertEqual(add_to_cart(cart, TEST_MENU, "咖啡", 1), "沒有這個品項：咖啡")
        self.assertEqual(cart, [])

    def test_杯數是0(self):
        cart = []
        self.assertEqual(add_to_cart(cart, TEST_MENU, "紅茶", 0), "數量要介於 1 到 10 杯")
        self.assertEqual(cart, [])

    def test_杯數超過10(self):
        cart = []
        self.assertEqual(add_to_cart(cart, TEST_MENU, "紅茶", 11), "數量要介於 1 到 10 杯")
        self.assertEqual(cart, [])

    def test_剛好10杯可以加(self):
        cart = []
        self.assertEqual(add_to_cart(cart, TEST_MENU, "紅茶", 10), "已加入 紅茶 x 10")
        self.assertEqual(len(cart), 10)

    def test_先檢查品項再檢查杯數(self):
        self.assertEqual(add_to_cart([], TEST_MENU, "咖啡", 0), "沒有這個品項：咖啡")


class TestA_RemoveItem(unittest.TestCase):
    def test_全部刪掉(self):
        cart = ["紅茶", "奶茶", "紅茶", "紅茶"]
        self.assertEqual(remove_item(cart, "紅茶"), 3)
        self.assertEqual(cart, ["奶茶"])

    def test_沒有這個品項回傳0(self):
        cart = ["奶茶"]
        self.assertEqual(remove_item(cart, "紅茶"), 0)
        self.assertEqual(cart, ["奶茶"])

    def test_空購物車(self):
        self.assertEqual(remove_item([], "紅茶"), 0)


class TestA_CountCups(unittest.TestCase):
    def test_統計杯數(self):
        self.assertEqual(count_cups(["紅茶", "奶茶", "紅茶"]), {"紅茶": 2, "奶茶": 1})

    def test_順序照第一次出現(self):
        result = count_cups(["奶茶", "紅茶", "奶茶"])
        self.assertIsNotNone(result)
        self.assertEqual(list(result.keys()), ["奶茶", "紅茶"])

    def test_空購物車回傳空dict(self):
        self.assertEqual(count_cups([]), {})


class TestB_CalcTotal(unittest.TestCase):
    def test_加總(self):
        self.assertEqual(calc_total(["紅茶", "奶茶", "紅茶"], TEST_MENU), 105)

    def test_空購物車是0元(self):
        self.assertEqual(calc_total([], TEST_MENU), 0)


class TestB_ApplyDiscount(unittest.TestCase):
    def test_未滿300不打折(self):
        self.assertEqual(apply_discount(100), 100)
        self.assertEqual(apply_discount(299), 299)

    def test_滿300打9折(self):
        self.assertEqual(apply_discount(300), 270)

    def test_小數無條件捨去(self):
        self.assertEqual(apply_discount(499), 449)

    def test_滿500打8折(self):
        self.assertEqual(apply_discount(500), 400)
        self.assertEqual(apply_discount(1000), 800)

    def test_0元(self):
        self.assertEqual(apply_discount(0), 0)


class TestB_RedeemPoints(unittest.TestCase):
    def test_可以換2杯(self):
        self.assertEqual(redeem_points(25), (2, 5))

    def test_不夠換(self):
        self.assertEqual(redeem_points(9), (0, 9))

    def test_剛好10點(self):
        self.assertEqual(redeem_points(10), (1, 0))

    def test_0點(self):
        self.assertEqual(redeem_points(0), (0, 0))


class TestB_BestSeller(unittest.TestCase):
    def test_找出最多杯(self):
        self.assertEqual(best_seller(["紅茶", "奶茶", "奶茶"]), "奶茶")

    def test_一樣多取先出現的(self):
        self.assertEqual(best_seller(["奶茶", "紅茶", "紅茶", "奶茶"]), "奶茶")

    def test_只有一杯(self):
        self.assertEqual(best_seller(["珍珠奶茶"]), "珍珠奶茶")

    def test_空清單回傳空字串(self):
        self.assertEqual(best_seller([]), "")


def run_main_with(inputs):
    """把 inputs 依序當成使用者輸入，執行 main()，回傳印出的所有文字。"""
    output = io.StringIO()
    with patch("builtins.input", side_effect=inputs), redirect_stdout(output):
        main()
    return output.getvalue()


class TestMainMenu(unittest.TestCase):
    """主選單測試：A、B 還沒寫完時也應該全部通過。"""

    def test_輸入0離開(self):
        self.assertIn("謝謝光臨", run_main_with(["0"]))

    def test_錯誤選項(self):
        self.assertIn("沒有這個選項", run_main_with(["9", "0"]))

    def test_杯數不是數字(self):
        self.assertIn("杯數請輸入數字", run_main_with(["2", "紅茶", "abc", "0"]))

    def test_空購物車不能結帳(self):
        self.assertIn("購物車是空的", run_main_with(["5", "0"]))

    def test_還沒賣出不能看人氣王(self):
        self.assertIn("今天還沒有賣出", run_main_with(["7", "0"]))

    def test_每個選項都不會當掉(self):
        inputs = ["1", "2", "紅茶", "2", "3", "紅茶", "4", "5", "6", "7", "0"]
        self.assertIn("謝謝光臨", run_main_with(inputs))


TEST_GROUPS = {
    "a": [TestA_ShowMenu, TestA_AddToCart, TestA_RemoveItem, TestA_CountCups],
    "b": [TestB_CalcTotal, TestB_ApplyDiscount, TestB_RedeemPoints, TestB_BestSeller],
    "main": [TestMainMenu],
}


def run_tests(which):
    """which 是 "a"、"b"、"main" 或 "all"。"""
    if which == "all":
        classes = TEST_GROUPS["a"] + TEST_GROUPS["b"] + TEST_GROUPS["main"]
    elif which in TEST_GROUPS:
        classes = TEST_GROUPS[which]
    else:
        print("用法：python drink_shop.py test [a | b | main]")
        sys.exit(2)

    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    for test_class in classes:
        suite.addTests(loader.loadTestsFromTestCase(test_class))
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    sys.exit(0 if result.wasSuccessful() else 1)


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "test":
        run_tests(sys.argv[2].lower() if len(sys.argv) >= 3 else "all")
    else:
        main()
