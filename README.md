# 飲料店點餐系統：Python 雙人協作練習

這是一個給兩個人一起練習的 Python 題目，**整個程式只有一個檔案 `drink_shop.py`**。從 GitHub 下載公版後，A 和 B 各自在自己的分支，完成同一個檔案裡屬於自己的那一區，最後由一個人把兩個分支合併回 `main`。

這題會練到的語法：`for` 迴圈、`while` 迴圈、`if / elif / else`、函式、`dict`、`list`，另外也會練到 Git 的分支和合併。

## 環境需求

- Python 3.10 以上，不需要安裝任何套件，自我檢查用的是 Python 內建的 `unittest`。
- Git，以及一個 GitHub 帳號。

> Windows 上如果打 `python` 沒有反應，把指令裡的 `python` 換成 `py`。

## 檔案結構

```
python-drink-shop-practice/
├─ drink_shop.py   整個程式（菜單、A 區、B 區、主選單、自我檢查）
├─ README.md       題目說明與 Git 步驟
└─ .gitignore
```

`drink_shop.py` 由上到下分成五段：

| 區段 | 內容 | 誰改 |
|---|---|---|
| 菜單 | `MENU` dict | 都不改 |
| **A 區** | 點餐功能的 4 個空函式 | **只有 A** |
| **B 區** | 結帳功能的 4 個空函式 | **只有 B** |
| 主選單 | `while` 迴圈＋`input()` 互動選單 | 都不改 |
| 自我檢查 | A、B、主選單的測試 | 都不改 |

A 區和 B 區用這樣的分隔線標出來，**每個人只改自己那一區的函式內容**：

```python
# ==================== A 區開始：點餐功能（只有 A 改這一區） ====================
...
# ==================== A 區結束 ====================
```

> **為什麼同一個檔案也不會衝突？** Git 合併時是一行一行比較的。A 只改 A 區、B 只改 B 區，兩邊改的行數中間隔著沒人動的程式碼，Git 就能自動把兩邊的修改合在一起。只有兩個人都改到同一行，或是改到緊貼在一起的行，才會產生衝突。

## 執行方式

在專案資料夾裡執行：

```powershell
python drink_shop.py
```

畫面會出現主選單。還沒寫完的功能，選了會顯示「這個功能尚未完成」，程式不會當掉。

```
===== 飲料店點餐系統 =====
1. 看菜單（A）
2. 點飲料（A）
3. 刪除品項（A）
4. 查看購物車（A）
5. 結帳（B）
6. 集點換杯（B）
7. 今日人氣王（B）
0. 離開
```

## 題目說明

### 共同規則

- 購物車是一個 `list`，**每一杯飲料存一個品名**，例如點 2 杯紅茶、1 杯奶茶，購物車就是 `["紅茶", "紅茶", "奶茶"]`。
- 菜單是一個 `dict`，key 是品名，value 是價格。
- 函式只用參數、用 `return` 回傳結果，**不要在函式裡用 `input()` 或 `print()`**，輸入輸出由主選單負責。
- 每個函式的 docstring 都有規格和提示，寫之前先讀一遍；寫完把 `pass` 刪掉。

### A 區：點餐功能

| 函式 | 要做什麼 | 練到的語法 | 範例 |
|---|---|---|---|
| `show_menu(menu)` | 把菜單整理成一行一行的文字 | for、dict、list | `{"紅茶": 30}` → `["1. 紅茶 30 元"]` |
| `add_to_cart(cart, menu, name, qty)` | 檢查後把飲料加進購物車，回傳結果訊息 | if/elif/else、for、list | `"奶茶", 2` → `"已加入 奶茶 x 2"` |
| `remove_item(cart, name)` | 刪掉購物車裡所有同名的飲料，回傳刪了幾杯 | while、list | `["紅茶","奶茶","紅茶"]` 刪 `"紅茶"` → `2` |
| `count_cups(cart)` | 統計每種飲料各幾杯 | for、if/else、dict | `["紅茶","奶茶","紅茶"]` → `{"紅茶": 2, "奶茶": 1}` |

`add_to_cart` 的判斷順序：

1. 品名不在菜單 → 回傳 `"沒有這個品項：咖啡"`。
2. 杯數小於 1 或大於 10 → 回傳 `"數量要介於 1 到 10 杯"`。
3. 其他 → 加進購物車，回傳 `"已加入 奶茶 x 2"`。

### B 區：結帳功能

| 函式 | 要做什麼 | 練到的語法 | 範例 |
|---|---|---|---|
| `calc_total(cart, menu)` | 計算原價總金額 | for、dict | `["紅茶","奶茶","紅茶"]` → `105` |
| `apply_discount(total)` | 依滿額規則打折 | if/elif/else | `300` → `270`、`500` → `400` |
| `redeem_points(points)` | 每 10 點換 1 杯，回傳（杯數, 剩餘點數） | while | `25` → `(2, 5)` |
| `best_seller(cart)` | 找出賣最多杯的品名 | for、if、dict | `["紅茶","奶茶","奶茶"]` → `"奶茶"` |

`apply_discount` 的規則：

- 滿 500 元（含）打 8 折。
- 滿 300 元（含）打 9 折。
- 其他不打折。
- 小數無條件捨去，例如 `499` → `449`。

### 自我檢查

A 執行：

```powershell
python drink_shop.py test a
```

B 執行：

```powershell
python drink_shop.py test b
```

合併後全部一起檢查：

```powershell
python drink_shop.py test
```

看到最後一行是 `OK` 就代表全部通過。剛下載時 A、B 的檢查會失敗，這是正常的，寫完才會通過；主選單的檢查（`python drink_shop.py test main`）則是一開始就會通過。

## Git 協作步驟

角色分配：

- **負責人**：建立 repo、上傳公版、最後合併（可以是 A 或 B 其中一位）。
- **A**：在 `feature-a` 分支寫 A 區。
- **B**：在 `feature-b` 分支寫 B 區。

### 1. 負責人：建立 repo 並上傳公版

在 GitHub 網頁建立一個新的空 repo（不要勾選自動產生 README），然後在專案資料夾裡執行：

```powershell
git init
```

```powershell
git add .
```

```powershell
git commit -m "公版程式"
```

```powershell
git branch -M main
```

```powershell
git remote add origin https://github.com/<帳號>/<repo 名稱>.git
```

```powershell
git push -u origin main
```

接著到 repo 的 **Settings → Collaborators** 邀請另一個人，對方接受邀請後才能推分支上去。

### 2. A、B：下載並開自己的分支

```powershell
git clone https://github.com/<帳號>/<repo 名稱>.git
```

```powershell
cd <repo 名稱>
```

A 執行：

```powershell
git switch -c feature-a
```

B 執行：

```powershell
git switch -c feature-b
```

### 3. A、B：寫程式、檢查、提交

寫完一個函式就可以提交一次，不用等全部寫完（B 把 `test a` 換成 `test b`）：

```powershell
python drink_shop.py test a
```

```powershell
git add drink_shop.py
```

```powershell
git commit -m "完成 show_menu"
```

提交前可以用 `git diff` 看一下改了哪些行，確認都在自己那一區裡。

### 4. A、B：推上 GitHub 並發 Pull Request

A 執行：

```powershell
git push -u origin feature-a
```

B 執行：

```powershell
git push -u origin feature-b
```

推完到 GitHub repo 頁面，會看到 **Compare & pull request** 按鈕，按下去，確認是「把 `feature-a`（或 `feature-b`）合併進 `main`」，寫好說明後送出。

### 5. 負責人：合併

1. 打開 A 的 Pull Request，到 **Files changed** 看改了什麼，確認綠色、紅色的行都在 A 區裡。
2. 按 **Merge pull request** → **Confirm merge**。
3. 用同樣的方式合併 B 的 Pull Request。因為兩人改的是同一個檔案的不同區段，GitHub 會顯示可以自動合併，不會出現衝突。

### 6. 大家：更新到最新版並驗收

```powershell
git switch main
```

```powershell
git pull
```

```powershell
python drink_shop.py test
```

全部通過後，執行 `python drink_shop.py`，七個功能都應該能正常使用。

### 另一種合併方式：在本機用 git merge

如果不想用 Pull Request，負責人也可以在自己的電腦合併：

```powershell
git switch main
```

```powershell
git pull
```

```powershell
git fetch origin
```

```powershell
git merge origin/feature-a
```

```powershell
git merge origin/feature-b
```

```powershell
git push
```

## 常見問題

- **檢查顯示 `None != ...`**：函式還沒有 `return`，或是還留著 `pass`。
- **合併時出現衝突（CONFLICT）**：代表有人改到自己區以外的地方，或兩人改到同一行。打開檔案找 `<<<<<<<`、`=======`、`>>>>>>>` 標記，保留正確的內容、刪掉標記後，再 `git add`、`git commit`。
- **`git push` 被拒絕**：確認已經接受 Collaborator 邀請，而且推的是自己的分支，不是 `main`。
