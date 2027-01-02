-- CASL/6502 tiny model in Lean
inductive Instr where
| ld (r : Nat) (v : Nat)
| adda (r : Nat) (v : Nat)
| lda (v : Nat)
| adc (v : Nat)
| ret
deriving Repr

structure CPU where
  gr1 : Nat := 0
  a : Nat := 0
deriving Repr

def step (c : CPU) : Instr → CPU
| .ld _ v => { c with gr1 := v }
| .adda _ v => { c with gr1 := c.gr1 + v }
| .lda v => { c with a := v }
| .adc v => { c with a := (c.a + v) % 256 }
| .ret => c

def run (c : CPU) : List Instr → CPU
| [] => c
| i :: rest => run (step c i) rest

theorem casl_10_plus_5 : (run {} [.ld 1 10, .adda 1 5, .ret]).gr1 = 15 := rfl
theorem cpu_10_plus_5 : (run {} [.lda 10, .adc 5, .ret]).a = 15 := rfl
