# 第 14 週專案：用 Lean 重做 Lambda Calculus

## 一、專案主題

本專案選擇老師建議的第一個方向：使用 Lean 重新展示 Lambda Calculus（λ 演算）的基本概念。

我使用 Lean 內建的函數語法 `fun x => ...` 來表示 lambda term，再利用 Lean 的計算與型別檢查功能，展示函數抽象、函數應用、β-reduction，以及 Church encoding。

這個專案的重點不是另外寫一個完整的 Lambda Calculus 直譯器，而是把有型別的 lambda term 直接寫在 Lean 裡，讓 Lean 自己執行函數化簡，並檢查數學性質是否成立。

## 二、專案檔案

```text
week14_lean_lambda/
├── LambdaCalculus.lean  # Lean 程式與證明範例
├── README.md            # 專案說明
├── lakefile.toml        # Lake 專案設定
└── lean-toolchain       # Lean 版本設定
```

## 三、程式實作內容

### 1. 基本組合子（Combinators）

程式定義了五個常見的組合子：

| 名稱 | Lambda 表示式 | 功能 |
|---|---|---|
| I | `λx.x` | 回傳原本的參數 |
| K | `λx.λy.x` | 接收兩個參數，只回傳第一個 |
| S | `λx.λy.λz.x z (y z)` | 把同一個參數傳給兩個函數 |
| B | `λx.λy.λz.x (y z)` | 函數合成 |
| C | `λx.λy.λz.x z y` | 交換函數的兩個參數 |

這些定義都可以用 Lean 的 `rfl` 證明其化簡結果，例如：

```lean
def I {α : Type} : α → α := fun x => x
example {α : Type} (x : α) : I x = x := rfl
```

這代表 Lean 展開 `I x` 後，會直接得到 `x`，左右兩邊在定義上相同。

### 2. Church Booleans

Church Boolean 不直接使用一般的 `Bool`，而是使用函數選擇兩個候選值中的一個：

```lean
abbrev CB (α : Type) := α → α → α

def ctrue {α : Type} : CB α := fun t _ => t
def cfalse {α : Type} : CB α := fun _ f => f
def cif {α : Type} (b : CB α) (t f : α) : α := b t f
```

`ctrue` 會選擇第一個參數，`cfalse` 會選擇第二個參數。再利用函數應用定義 NOT、AND 和 OR。

例如：

```lean
#eval cif ctrue "YES" "NO"
#eval cif cfalse "YES" "NO"
```

結果分別是 `YES` 和 `NO`。

### 3. Church Numerals

Church Numeral 使用「重複套用函數幾次」來表示自然數：

- 0：不執行函數，直接回傳起始值。
- 1：執行一次函數。
- 2：執行兩次函數。
- 3：執行三次函數。

程式定義 `c0`、`c1`、`c2`、`c3`，並實作後繼、加法與乘法。

```lean
#eval decode (succ c3)
#eval decode (add c2 c3)
#eval decode (mul c2 c3)
```

預期結果分別是：

```text
4
5
6
```

而且程式也使用 `example ... := rfl` 證明這些結果，不只是顯示計算結果而已。

### 4. Church Pairs

Church Pair 使用函數把兩個值包在一起，再由選擇函數取得第一個或第二個值。

```lean
example {α : Type} (a b : α) : first (pair a b) = a := rfl
example {α : Type} (a b : α) : second (pair a b) = b := rfl
```

這兩個例子證明 pair 的第一個元素和第二個元素都能正確取回。

### 5. Lean 原生函數與 β-reduction

Lean 本身就支援函數抽象和函數應用，因此可以直接展示 β-reduction：

```lean
#eval (fun x : Nat => x + 1) 41
example : (fun x : Nat => x + 1) 41 = 42 := rfl
```

`#eval` 會執行並顯示結果；`example` 則要求 Lean 檢查等式是否成立。`rfl` 表示左右兩邊可以透過定義展開與化簡變成相同的形式。

## 四、為什麼 Lean 可以證明這些結果？

Lean 把命題當成型別，把證明當成符合該型別的值。當我寫下：

```lean
example : decode (add c2 c3) = 5 := rfl
```

我是在要求 Lean 證明 `decode (add c2 c3) = 5`。Lean 會展開 `decode`、`add`、`c2`、`c3` 等定義，計算出左邊的結果是 5。當左右兩邊經過化簡後相同，`rfl` 就能提供證明。

因此，程式裡的 `#eval` 是讓我觀察執行結果，`example` 則是讓 Lean 檢查數學命題。兩者用途不同。

## 五、有型與無型 Lambda Calculus 的差別

本專案使用 Lean 的有型別函數。Lean 需要每個函數與參數都有符合規則的型別，所以不能任意把一個函數套用到自己身上，例如無型 Lambda Calculus 常見的 `x x` 自我套用，在一般 Lean 型別系統中會遇到型別不相容的問題。

因此，本專案重點放在組合子、Church 布林值、Church 數字和 Church Pair 等有型別的 Lambda Calculus 範例。這不是完整實作無型 Lambda Calculus 的語法樹、變數替換與求值器；這樣也能清楚說明 Lean 本身函數語法的能力與限制。

## 六、如何執行

### 安裝

1. 安裝 VS Code。
2. 安裝 Lean 4 擴充套件。
3. 安裝 Lean 官方版本管理工具 `elan`，讓專案依照 `lean-toolchain` 使用指定版本。
4. 將本專案資料夾打開。

官方安裝資料：

- https://lean-lang.org/install/
- https://lean-lang.org/install/manual/

### 編譯專案

在專案資料夾開啟終端機，執行：

```bash
lake build
```

也可以直接檢查單一檔案：

```bash
lean LambdaCalculus.lean
```

程式中的 `#eval` 會顯示計算結果，而 `example` 會在編譯時由 Lean 檢查證明。

## 七、心得

這次專案讓我更了解 Lambda Calculus 的基本觀念。以前看到 λ 演算會覺得它只有一些抽象的符號，但實際用 Lean 寫出來之後，發現函數可以表示真假、自然數，甚至可以表示一組資料。這就是 Church encoding 最有趣的地方。

我也理解到 Lean 不只是拿來計算結果，它還可以檢查數學證明。例如 `#eval` 可以算出 Church 數字的結果，而 `rfl` 可以證明化簡後的等式。這讓我知道「算出答案」和「證明答案正確」是兩件不同的事情。

另外，Lean 是有型別的語言，和無型 Lambda Calculus 有一些差異。這次實作讓我學到型別系統會限制部分自我套用的寫法，但也讓程式與證明更容易被檢查。

## 八、AI 使用聲明

本專案有使用 ChatGPT 協助整理 Lambda Calculus 的概念、規劃 Lean 程式架構，以及撰寫初稿與 README 說明。程式內容參考老師提供的 Lean Lambda Calculus 範例，再整理成包含組合子、Church Booleans、Church Numerals、Church Pairs 和 Lean 化簡證明的獨立專案。

## 九、參考資料

1. https://github.com/ccc115a/alg/tree/main/_more/homework/week14-lean
2. https://github.com/ccc-lean/lean-minilib
3. https://github.com/ccc-lean/leanai
4. https://lean-lang.org/install/
5. https://lean-lang.org/install/manual/
