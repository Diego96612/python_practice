# 飲料店點餐系統：Python 雙人協作練習

兩個人一起練習的 Python 小題目。整個程式只有一個檔案 `drink_shop.py`（50 行以內）。A、B 各自開分支，完成檔案裡自己那一區的函式，最後由一個人合併回 `main`。

會練到的語法：`for`、`while`、`if / elif / else`、函式、`dict`、`list`，以及 Git 的分支和合併。

## 環境需求

- Python 3.10 以上，不用安裝任何套件。
- Git，以及一個 GitHub 帳號。

> Windows 上如果打 `python` 沒有反應，把指令裡的 `python` 換成 `py`。

## 執行方式

```powershell
python drink_shop.py
```

```
1 點飲料(A)  2 刪除(A)  3 結帳(B)  4 集點換杯(B)  0 離開：
```

還沒寫完的功能，選了會顯示「（尚未完成）」，程式不會當掉。

## 題目

購物車 `cart` 是一個 `list`，**每一杯存一個品名**，例如 `["紅茶", "紅茶", "奶茶"]`；菜單 `MENU` 是 `dict`，品名對價格。

函式只能用參數、用 `return` 回傳結果，**不要在函式裡用 `input()` 或 `print()`**。寫完記得把 `pass` 刪掉。

### A 區：點餐

| 函式 | 規格 | 範例 |
|---|---|---|
| `add_to_cart(cart, name, qty)` | 品名不在 `MENU` → `"沒有這個品項"`；杯數不在 1～10 → `"數量要 1～10 杯"`；否則用 `for` 加進購物車 | `"奶茶", 2` → `"已加入 奶茶 x 2"` |
| `remove_item(cart, name)` | 用 `while` 刪掉購物車裡所有同名的飲料 | `["紅茶","奶茶","紅茶"]` 刪紅茶 → `"刪掉 2 杯 紅茶"` |

### B 區：結帳

| 函式 | 規格 | 範例 |
|---|---|---|
| `checkout(cart)` | 用 `for` 到 `MENU` 查價加總；滿 500 打 8 折、滿 300 打 9 折，其他不打折，小數無條件捨去 | `["紅茶","奶茶","紅茶"]` → `105`；原價 `499` → `449` |
| `redeem_points(points)` | 用 `while` 每 10 點換 1 杯 | `25` → `(2, 5)`；`9` → `(0, 9)` |

### 自己測試

除了執行主程式，也可以直接呼叫自己的函式來測（B 在 A 還沒完成前，可以用這個方法測）：

```powershell
python -c "from drink_shop import checkout; print(checkout(['紅茶', '奶茶', '紅茶']))"
```

```powershell
python -c "from drink_shop import redeem_points; print(redeem_points(25))"
```

## Git 協作步驟

### 1. 下載並開自己的分支

```powershell
git clone https://github.com/Diego96612/python_practice.git
```

```powershell
cd python_practice
```

A 執行：

```powershell
git switch -c feature-a
```

B 執行：

```powershell
git switch -c feature-b
```

> 另一位練習者要先被邀請成 repo 的 Collaborator（**Settings → Collaborators**），接受邀請後才能推分支上去。

### 2. 寫程式、提交、推上去

只改自己那一區，提交前可以用 `git diff` 確認改的行都在自己區裡：

```powershell
git add drink_shop.py
```

```powershell
git commit -m "完成 A 區"
```

A 推 `feature-a`，B 把下面的 `feature-a` 換成 `feature-b`：

```powershell
git push -u origin feature-a
```

### 3. 發 Pull Request 並合併

1. 到 GitHub repo 頁面按 **Compare & pull request**，把自己的分支合併進 `main`。
2. 負責合併的人在 **Files changed** 確認改的行都在對應的區裡，再按 **Merge pull request**。
3. 兩個 PR 依序合併。兩人改的是同一個檔案的不同區，Git 會自動合併，不會衝突。

### 4. 更新到最新版並驗收

```powershell
git switch main
```

```powershell
git pull
```

```powershell
python drink_shop.py
```

四個功能都能正常使用就完成了。

## 常見問題

- **一直顯示「（尚未完成）」**：函式還沒有 `return`，或還留著 `pass`。
- **合併時出現衝突（CONFLICT）**：代表有人改到自己區以外的地方。打開檔案找 `<<<<<<<`、`=======`、`>>>>>>>` 標記，留下正確內容、刪掉標記，再 `git add`、`git commit`。
