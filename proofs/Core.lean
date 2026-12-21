import Std
set_option maxHeartbeats 2000000
namespace TritProof

def digit (x : Int) : Int := x % 3
def b27 (a b c : Int) : Int := 9*a+3*b+c
def t5 (a b c d e : Int) : Int := 81*a+27*b+9*c+3*d+e
def crt (a b : Int) : Int := (81*a+28*b)%108

-- Balanced trits are digits offset by one.
theorem trit_mul_closed (a b : Int) (ha : -1 ≤ a ∧ a ≤ 1)
    (hb : -1 ≤ b ∧ b ≤ 1) : -1 ≤ a*b ∧ a*b ≤ 1 := by
  have h : a = -1 ∨ a = 0 ∨ a = 1 := by omega
  rcases h with h | h | h <;> subst a <;> simp <;> omega

theorem b27_decode_encode (x : Int) (h : 0 ≤ x ∧ x < 27) :
    b27 (x/9) (x/3%3) (x%3) = x := by
  unfold b27
  omega

theorem b27_encode_decode (a b c : Int)
    (ha : 0 ≤ a ∧ a < 3) (hb : 0 ≤ b ∧ b < 3) (hc : 0 ≤ c ∧ c < 3) :
    b27 a b c / 9 = a ∧ b27 a b c / 3 % 3 = b ∧ b27 a b c % 3 = c := by
  unfold b27
  omega

theorem crt_roundtrip (x : Int) (h : 0 ≤ x ∧ x < 108) :
    crt (x%4) (x%27) = x := by
  unfold crt
  omega

theorem crt_inverse (a b : Int) (ha : 0 ≤ a ∧ a < 4)
    (hb : 0 ≤ b ∧ b < 27) : crt a b % 4 = a ∧ crt a b % 27 = b := by
  unfold crt
  omega

theorem t5_roundtrip (x : Int) (h : 0 ≤ x ∧ x < 243) :
    t5 (x/81) (x/27%3) (x/9%3) (x/3%3) (x%3) = x := by
  unfold t5
  omega

theorem t5_range (a b c d e : Int)
    (ha : 0 ≤ a ∧ a < 3) (hb : 0 ≤ b ∧ b < 3)
    (hc : 0 ≤ c ∧ c < 3) (hd : 0 ≤ d ∧ d < 3) (he : 0 ≤ e ∧ e < 3) :
    0 ≤ t5 a b c d e ∧ t5 a b c d e < 243 := by
  unfold t5
  omega

theorem t5_inverse (a b c d e : Int)
    (ha : 0 ≤ a ∧ a < 3) (hb : 0 ≤ b ∧ b < 3)
    (hc : 0 ≤ c ∧ c < 3) (hd : 0 ≤ d ∧ d < 3) (he : 0 ≤ e ∧ e < 3) :
    let x := t5 a b c d e
    x/81 = a ∧ x/27%3 = b ∧ x/9%3 = c ∧ x/3%3 = d ∧ x%3 = e := by
  dsimp
  unfold t5
  omega

theorem t5_padding (x : Int) (h : 0 ≤ x ∧ x < 81) : (3*x)%3 = 0 := by omega

theorem dot_term_bound (x w : Int) (hx : -128 ≤ x ∧ x ≤ 127)
    (hw : -1 ≤ w ∧ w ≤ 1) : -128 ≤ x*w ∧ x*w ≤ 128 := by
  have h : w = -1 ∨ w = 0 ∨ w = 1 := by omega
  rcases h with h | h | h <;> subst w <;> simp <;> omega

theorem dot_prefix_bound (s x : Int) (n : Int)
    (hs : -128*n ≤ s ∧ s ≤ 128*n) (hx : -128 ≤ x ∧ x ≤ 128) :
    -128*(n+1) ≤ s+x ∧ s+x ≤ 128*(n+1) := by omega

theorem dot_int32_bound (s n : Int) (hn : 0 ≤ n ∧ n ≤ 16777215)
    (hs : -128*n ≤ s ∧ s ≤ 128*n) : -2147483648 ≤ s ∧ s ≤ 2147483647 := by omega

-- A lossless envelope retains source bytes even when projection is many-to-one.
def envelope (project : List UInt8 → String) (source : List UInt8) :=
  (project source, source)
theorem envelope_roundtrip (project : List UInt8 → String) (source : List UInt8) :
    (envelope project source).2 = source := by rfl

-- Independent straight-line mathematical MIR fragment (unbounded integers).
inductive Expr where
  | lit : Int → Expr
  | var : Nat → Expr
  | add : Expr → Expr → Expr
def eval (env : Nat → Int) : Expr → Int
  | .lit n => n
  | .var n => env n
  | .add a b => eval env a + eval env b
def smartAdd : Expr → Expr → Expr
  | .lit a, .lit b => .lit (a+b)
  | a, b => .add a b
theorem smartAdd_correct (env : Nat → Int) (a b : Expr) :
    eval env (smartAdd a b) = eval env a + eval env b := by
  cases a <;> cases b <;> rfl
def optimize : Expr → Expr
  | .lit n => .lit n
  | .var n => .var n
  | .add a b => smartAdd (optimize a) (optimize b)
theorem optimize_preserves (env : Nat → Int) (e : Expr) :
    eval env (optimize e) = eval env e := by
  induction e with
  | lit n => rfl
  | var n => rfl
  | add a b ia ib => simp [optimize, smartAdd_correct, eval, ia, ib]

-- Nontrivial local rewrite; composition with traversal is future work.
theorem fold_add_constants (env : Nat → Int) (a b : Int) :
    eval env (.add (.lit a) (.lit b)) = eval env (.lit (a+b)) := by rfl
end TritProof
