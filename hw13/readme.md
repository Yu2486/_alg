# Lean 證明解說：Lean 證明了什麼？為何那樣就算證明完畢？

## 一、作業說明

這次閱讀老師提供的 `lean-minilib` 範例，以及《用 Lean 學數學》的教材。我理解到，Lean 不只是一般的程式語言，也是一套可以把數學命題寫成形式化語句，並檢查證明是否正確的工具。

我選擇解說 `lean-minilib/Minilib/Logic.lean` 裡的 **Russell 悖論（羅素悖論）**。這個例子容易用白話理解，而且可以看到 Lean 如何把反證法拆成幾個明確步驟。

參考資料：

1. [lean-minilib 專案](https://github.com/ccc-lean/lean-minilib/)
2. [Lean minilib 的 Logic 範例](https://github.com/ccc-lean/lean-minilib/blob/main/Examples/Logic.lean)
3. [Lean minilib 的邏輯定理原始碼](https://github.com/ccc-lean/lean-minilib/blob/main/Minilib/Logic.lean)
4. [minilib 書：Logic（較舊版本）](https://ccc-lean.github.io/lean-minilib-books/book/html/Logic.html)
5. [用 Lean 學 AI 數學證明](https://cccbook.github.io/cccbook2026/電腦/數學/用Lean學AI數學證明/)
6. [用 Lean 學數學](https://cccbook.github.io/cccbook2026/電腦/數學/用Lean學數學/)
7. [Lean 官方安裝說明](https://lean-lang.org/install/)
8. [Lean 官方手動安裝手冊](https://lean-lang.org/install/manual/)

## 二、Lean 證明的核心想法

一般數學證明會先說明要證明的命題，再從已知條件和定義出發，使用正確的推理規則，最後得到結論。

Lean 把這個過程變得更嚴格：

- **命題（Proposition）**：要證明的數學敘述，在 Lean 中通常使用 `Prop` 表示。
- **證明（Proof）**：能夠符合該命題型別的證明內容。
- **定理（Theorem）**：使用 `theorem` 宣告命題，並提供 Lean 能檢查的證明。
- **目標（Goal）**：目前還需要完成的證明工作。每一步證明都要讓目標逐漸變簡單，最後全部解決。

Lean 背後使用「命題即型別、證明即該型別的值」這個想法。可以把它理解成：數學命題是一種型別，而證明就是一個符合這種型別的資料。Lean 的核心檢查器會檢查證明內容的型別是否真的符合我們宣告的命題。

所以，Lean 顯示證明完成，不是因為程式跑出 `True`，也不是因為程式設計者說自己證明好了，而是因為 Lean 檢查過證明內容，確認它符合要證明的命題。

## 三、我看懂的例子：Russell 悖論

在 `Minilib/Logic.lean` 中，Russell 悖論的 Lean 程式如下：

```lean
theorem russell {α : Type} (r : α → α → Prop) :
    ¬ ∃ s, ∀ x, r x s ↔ ¬ r x x := by
  intro ⟨s, hs⟩
  have h := hs s
  have hn : ¬ r s s := fun hr => h.mp hr hr
  exact hn (h.mpr hn)
```

### 1. 這個定理在說什麼？

先看定理的內容：

```lean
¬ ∃ s, ∀ x, r x s ↔ ¬ r x x
```

它的意思是：對任何型別 `α` 和任何二元關係 `r`，都不存在一個 `s`，讓所有 `x` 都符合以下條件：

```text
r x s  等價於  x 不會與自己有關係
```

其中：

- `α : Type`：代表元素所屬的型別，可以想成一個集合中的元素種類。
- `r : α → α → Prop`：代表一種二元關係，輸入兩個元素後，得到一個命題。
- `r x s`：代表 `x` 和 `s` 之間具有關係 `r`。
- `¬ P`：代表「P 不成立」，在邏輯上等於 `P → False`。
- `∃ s`：代表「存在一個 s」。
- `∀ x`：代表「對所有 x 都成立」。
- `↔`：代表雙向等價，也就是左右兩邊可以互相推出。

如果把 `r x s` 想成「x 屬於集合 s」，那麼條件就像是在說：集合 `s` 裡面剛好放入所有不屬於自己的集合。Russell 悖論指出，這種集合不可能存在。

### 2. 證明的數學想法

整個證明使用反證法：

1. 先假設真的存在這樣的 `s`。
2. 因為條件說「對所有 x 都成立」，所以把 `x` 設成 `s` 本身。
3. 就得到 `r s s ↔ ¬ r s s`，也就是「s 和自己有關係，等價於 s 和自己沒有關係」。
4. 假設 `r s s` 成立，利用等價關係可以推出 `¬ r s s`，因此得到矛盾。
5. 所以 `¬ r s s` 成立；但再利用等價關係的另一個方向，又能推出 `r s s`，再次與 `¬ r s s` 矛盾。
6. 原本假設的 `s` 不可能存在，因此定理成立。

### 3. Lean 程式逐行解釋

**第一行：宣告要證明的定理**

```lean
theorem russell {α : Type} (r : α → α → Prop) :
    ¬ ∃ s, ∀ x, r x s ↔ ¬ r x x := by
```

`theorem` 表示要建立一個定理，後面是定理名稱和要證明的命題。`by` 表示接下來會用一系列證明步驟完成目標。

**第二行：先假設存在符合條件的 s**

```lean
intro ⟨s, hs⟩
```

因為要證明的是「不存在 s」，所以反證法先暫時假設「存在 s」。`intro` 把這個假設帶進目前的證明環境；`⟨s, hs⟩` 則把存在量詞拆開，取出元素 `s`，以及它符合條件的證據 `hs`。

**第三行：把 x 設成 s 自己**

```lean
have h := hs s
```

`hs` 說明對所有 `x` 都成立，因此可以把 `s` 代入 `x`。得到：

```text
h : r s s ↔ ¬ r s s
```

這就是悖論的關鍵：某個命題等價於它自己的否定。

**第四行：建立「r s s 不成立」的證據**

```lean
have hn : ¬ r s s := fun hr => h.mp hr hr
```

這一行使用函數建立一個否定命題的證明。

- `hr` 暫時代表 `r s s` 成立。
- `h.mp hr` 使用等價關係的正向，把 `r s s` 推成 `¬ r s s`。
- 再把 `hr` 傳給 `h.mp hr`，就得到矛盾 `False`。

因此 `hn` 成功證明了 `¬ r s s`。

**第五行：完成反證**

```lean
exact hn (h.mpr hn)
```

`h.mpr hn` 使用等價關係的反向，從 `¬ r s s` 推出 `r s s`。再把這個結果交給 `hn`，就得到 `False`。

因為一開始是假設存在這樣的 `s`，現在卻由這個假設推導出矛盾，所以原本的存在假設不成立。這也正好完成整個定理要求的「不存在這樣的 s」。

## 四、為什麼這樣就算證明完畢？

我認為最重要的是 Lean 並不是只看程式碼看起來有沒有道理，而是檢查每一步的型別和推論是否正確。

在這個例子中，Lean 會確認：

1. `intro` 引入的假設，確實符合目前目標需要的前提。
2. `hs s` 的使用正確，因為 `hs` 是對所有 `x` 成立的命題，可以代入 `s`。
3. `hn` 的內容真的能產生 `False`，因此它的型別確實是 `¬ r s s`。
4. `h.mpr hn` 的結果確實是 `r s s`。
5. `hn (h.mpr hn)` 確實產生矛盾 `False`，符合目前最後需要證明的目標。

當所有目標都已經被解決，而且證明內容的型別完全符合定理宣告的命題，Lean 的核心檢查器就會接受這個定理。這就是為什麼編譯通過可以當成形式化證明完成的依據。

### 常見語法的用途

| Lean 語法 | 用途 | 白話理解 |
|---|---|---|
| `theorem` | 宣告定理 | 我現在要證明一個命題 |
| `by` | 開始 tactic 證明區塊 | 接下來開始列出推理步驟 |
| `intro` | 引入前提或變數 | 先把已知條件拿進來 |
| `have` | 建立中間結果 | 先證明一個等一下會用到的小結論 |
| `exact` | 提供符合目標型別的證據 | 這個結果就是我要的證明 |
| `cases` | 依照不同情況拆開 | 分別處理每一種可能 |
| `rfl` | 證明定義上相同的等式 | 左右兩邊本來就是同一個東西 |
| `simp` | 使用簡化規則整理目標 | 讓 Lean 自動化簡容易處理的部分 |

## 五、其他 Logic 範例讓我理解的觀念

`Examples/Logic.lean` 還包含幾個例子：

- **排中律**：`P ∨ ¬ P`，表示命題 P 成立，或 P 不成立。這是經典邏輯的重要原則。
- **雙重否定消去**：`¬ ¬ P → P`，表示「P 不可能不成立」可以推出 P。
- **德摩根律**：說明否定如何和 AND、OR 這些邏輯運算互相轉換。
- **逆否命題**：如果 `P → Q`，就可以推出 `¬ Q → ¬ P`。
- **全稱與存在量詞**：例如 `¬ (∀ x, P x) ↔ ∃ x, ¬ P x`，表示不是每個元素都符合條件，就代表至少有一個元素不符合。
- **數學歸納法**：先證明起始情況，再證明前一個成立時下一個也成立，就可以得到所有自然數都成立。

這些例子讓我知道，Lean 可以把數學中常見的邏輯規則和證明方式寫成程式，並讓電腦逐步檢查。

## 六、Lean 如何避免「看起來證明了，其實沒有證明」？

Lean 的證明通常會經過 elaboration（把人寫的語法與 tactic 轉成正式的證明項）以及核心型別檢查。tactic 可以協助找出證明步驟，但最後仍要交出符合定理型別的證明內容，並由 Lean 核心檢查器確認。

有兩點需要特別注意：

1. **`sorry` 不是完整證明。** 它是暫時留下未完成證明的佔位符。即使某些情況可以讓程式繼續檢查，也不能把含有 `sorry` 的內容當成已完成的數學證明。
2. **公理是證明所依賴的前提。** 如果定理使用了 `axiom`，Lean 是在接受該公理的前提下檢查定理，不代表 Lean 也證明了這條公理本身。因此要檢查定理依賴哪些公理，可以使用：

```lean
#print axioms Minilib.russell
```

`Minilib/Logic.lean` 將排中律 `em` 列為這個邏輯模組的公理。不過，上面解說的 `russell` 證明沒有使用排中律；它直接從等價關係推導出矛盾。這讓我知道，一個 Lean 定理除了要看最後有沒有通過，也應該確認它用了哪些假設。

## 七、安裝 Lean 與檢查範例

### 建議安裝方式

官方目前建議使用 VS Code 搭配官方 Lean 4 擴充套件，並按照擴充套件的 Setup Guide 完成安裝。`elan` 是 Lean 的版本管理工具，會依照專案中的 `lean-toolchain` 選擇需要的 Lean 版本。

官方安裝入口：

- https://lean-lang.org/install/
- https://lean-lang.org/install/manual/

Windows 手動安裝時，官方手冊列出的主要步驟如下：

1. 安裝 VS Code。
2. 確認 Git 與 curl 可以在命令提示字元或 PowerShell 中執行。
3. 下載並執行 elan 安裝程式：

```powershell
curl -O --location https://elan.lean-lang.org/elan-init.ps1
powershell -ExecutionPolicy Bypass -f elan-init.ps1
del elan-init.ps1
```

4. 開啟 VS Code，安裝由 `leanprover` 發佈的 **Lean 4** 擴充套件。
5. 依照 Lean Setup Guide 完成環境設定。
6. 新增 `Test.lean`，輸入以下內容測試：

```lean
#eval 1 + 1
```

如果沒有錯誤，而且 Lean 顯示運算結果，就代表基本環境已經可以使用。

### 下載及編譯 minilib 範例

```bash
git clone https://github.com/ccc-lean/lean-minilib.git
cd lean-minilib
lake build
```

若只想建置邏輯範例，可以執行：

```bash
lake build Examples
```

目前 `lean-minilib` 專案的 `lean-toolchain` 指定 `leanprover/lean4:v4.36.0`。使用 `elan` 時，會依照專案設定選擇對應版本。這個專案的 README 也說明它是一個精簡 Lean 函式庫，不依賴 Mathlib，並將 `Examples/` 中的範例作為編譯測試。

## 八、心得

這次看 Lean 證明，我最大的收穫是理解「證明完成」不是把程式寫到沒有錯字而已，而是每個步驟都必須符合數學規則。像 Russell 悖論的例子，原本用白話講會覺得有點抽象，但拆成 Lean 的 `intro`、`have` 和 `exact` 之後，就能清楚看到它先假設存在，再把自己代入條件，最後推出矛盾。

我也理解到 Lean 和一般程式的目的不太一樣。一般程式通常是輸入資料後計算結果；Lean 則是把要證明的命題當成目標，再建立一份能通過型別檢查的證明。只要證明的型別符合定理，而且所有目標都完成，Lean 的核心檢查器就能確認這份形式化證明在所使用的定義與公理下是正確的。

## 九、AI 使用聲明

本份 README 有使用 ChatGPT 協助閱讀 Lean 範例、整理證明步驟及撰寫說明。主要證明內容依據 `ccc-lean/lean-minilib` 的 `Minilib/Logic.lean` 與 `Examples/Logic.lean`，並以自己的文字解釋其數學意義及 Lean 語法。
