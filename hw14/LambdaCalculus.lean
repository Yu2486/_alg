/-!
# 第 14 週專案：用 Lean 重做 Lambda Calculus

本專案使用 Lean 內建的函數語法 `fun x => ...` 直接表示有型別的 lambda term，
並用 `#eval` 觀察計算結果、用 `rfl` 檢查可由定義展開完成的 beta-reduction。

注意：這是一個以 Lean 作為宿主語言的有型別 lambda calculus 示範，
不是完整的無型 lambda calculus 直譯器。
-/

namespace Week14Lambda

/-! ## 1. 基本組合子 Combinators -/

/-- I = λx.x：回傳原本的參數。 -/
def I {α : Type} : α → α := fun x => x

/-- K = λx.λy.x：接收兩個參數，只回傳第一個。 -/
def K {α β : Type} : α → β → α := fun x _ => x

/-- S = λx.λy.λz.x z (y z)：把同一個 z 傳給兩個函數。 -/
def S {α β γ : Type} : (α → β → γ) → (α → β) → α → γ :=
  fun x y z => x z (y z)

/-- B = λx.λy.λz.x (y z)：函數合成。 -/
def B {α β γ : Type} : (β → γ) → (α → β) → α → γ :=
  fun x y z => x (y z)

/-- C = λx.λy.λz.x z y：交換函數的兩個參數。 -/
def C {α β γ : Type} : (α → β → γ) → β → α → γ :=
  fun x y z => x z y

-- Lean 可以將函數定義展開，因此這些 beta-reduction 可由 rfl 完成。
example {α : Type} (x : α) : I x = x := rfl
example {α β : Type} (x : α) (y : β) : K x y = x := rfl
example {α β γ : Type} (f : α → β → γ) (g : α → β) (x : α) :
    S f g x = f x (g x) := rfl
example {α β γ : Type} (f : β → γ) (g : α → β) (x : α) :
    B f g x = f (g x) := rfl
example {α β γ : Type} (f : α → β → γ) (b : β) (a : α) :
    C f b a = f a b := rfl

/-! ## 2. Church Booleans：用函數表示真假 -/

/-- Church Boolean：從兩個候選結果中選擇一個。 -/
abbrev CB (α : Type) := α → α → α

/-- TRUE = λt.λf.t：選擇第一個參數。 -/
def ctrue {α : Type} : CB α := fun t _ => t

/-- FALSE = λt.λf.f：選擇第二個參數。 -/
def cfalse {α : Type} : CB α := fun _ f => f

/-- IF b t f = b t f。 -/
def cif {α : Type} (b : CB α) (t f : α) : α := b t f

/-- NOT：交換 TRUE 與 FALSE 的選擇。 -/
def cnot {α : Type} (p : CB (CB α)) : CB α := p cfalse ctrue

/-- AND：p 為真時才回傳 q，否則回傳 FALSE。 -/
def cand {α : Type} (p : CB (CB α)) (q : CB α) : CB α := p q cfalse

/-- OR：p 為真就回傳 TRUE，否則回傳 q。 -/
def cor {α : Type} (p : CB (CB α)) (q : CB α) : CB α := p ctrue q

-- 用具體數字測試 IF。
example : cif (ctrue : CB Nat) 10 20 = 10 := rfl
example : cif (cfalse : CB Nat) 10 20 = 20 := rfl

-- 驗證 NOT、AND、OR 的基本行為。
example : cnot (ctrue : CB (CB Nat)) = (cfalse : CB Nat) := by
  funext t f
  rfl

example : cnot (cfalse : CB (CB Nat)) = (ctrue : CB Nat) := by
  funext t f
  rfl

example : cand (ctrue : CB (CB Nat)) (cfalse : CB Nat) = (cfalse : CB Nat) := by
  funext t f
  rfl

example : cor (cfalse : CB (CB Nat)) (ctrue : CB Nat) = (ctrue : CB Nat) := by
  funext t f
  rfl

#eval cif ctrue "YES" "NO"
#eval cif cfalse "YES" "NO"
#eval cif (cnot ctrue) "YES" "NO"

/-! ## 3. Church Numerals：用函數重複次數表示自然數

Church numeral n 的想法是：給定函數 f 和起始值 x，重複套用 f 共 n 次。
例如 3 就是 λf.λx.f (f (f x))。
-/

/-- Church numeral 的型別。 -/
abbrev ChurchNat (α : Type) := (α → α) → α → α

/-- 0 = λf.λx.x -/
def c0 {α : Type} : ChurchNat α := fun _ x => x

/-- 1 = λf.λx.f x -/
def c1 {α : Type} : ChurchNat α := fun f x => f x

/-- 2 = λf.λx.f (f x) -/
def c2 {α : Type} : ChurchNat α := fun f x => f (f x)

/-- 3 = λf.λx.f (f (f x)) -/
def c3 {α : Type} : ChurchNat α := fun f x => f (f (f x))

/-- 後繼：succ n = n 再多套用一次 f。 -/
def succ {α : Type} (n : ChurchNat α) : ChurchNat α :=
  fun f x => f (n f x)

/-- 加法：先執行 n 次，再執行 m 次。 -/
def add {α : Type} (m n : ChurchNat α) : ChurchNat α :=
  fun f x => m f (n f x)

/-- 乘法：將 n 所代表的函數重複 m 次。 -/
def mul {α : Type} (m n : ChurchNat α) : ChurchNat α :=
  fun f => m (n f)

/-- 把 Church numeral 轉成一般自然數，方便觀察計算結果。 -/
def decode (n : ChurchNat Nat) : Nat := n Nat.succ 0

#eval decode c0
#eval decode c1
#eval decode c2
#eval decode c3
#eval decode (succ c3)
#eval decode (add c2 c3)
#eval decode (mul c2 c3)

-- 這些定理表示 Church numeral 的運算真的化簡成預期的自然數。
example : decode c0 = 0 := rfl
example : decode c3 = 3 := rfl
example : decode (succ c3) = 4 := rfl
example : decode (add c2 c3) = 5 := rfl
example : decode (mul c2 c3) = 6 := rfl

/-! ## 4. Church Pairs：用函數表示一組資料 -/

/-- Church Pair：接收一個選擇函數，並把兩個元素交給它。 -/
abbrev ChurchPair (α : Type) := (α → α → α) → α

def pair {α : Type} (a b : α) : ChurchPair α := fun choose => choose a b

def first {α : Type} (p : ChurchPair α) : α := p (fun a _ => a)
def second {α : Type} (p : ChurchPair α) : α := p (fun _ b => b)

example {α : Type} (a b : α) : first (pair a b) = a := rfl
example {α : Type} (a b : α) : second (pair a b) = b := rfl

#eval first (pair "left" "right")
#eval second (pair "left" "right")

/-! ## 5. Lean 原生函數的 beta-reduction -/

-- (λx.x + 1) 41
#eval (fun x : Nat => x + 1) 41
example : (fun x : Nat => x + 1) 41 = 42 := rfl

-- (λx.λy.x + y) 3 4
#eval (fun x y : Nat => x + y) 3 4
example : (fun x y : Nat => x + y) 3 4 = 7 := rfl

end Week14Lambda
