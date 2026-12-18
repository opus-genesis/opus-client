/-
  lean-oracle: runs the original Lean sBPF semantics (lean-svm-jit's verifyProgram and runFuel, at
  the pinned commit) on one case, with the same arguments as native/svm's svm_run:

    lean-oracle TEXT HEADER RODATA STACK HEAP INPUT          (all lowercase hex)

  HEADER is 140 bytes: cu, pc, r0..r10, then the rodata, stack, heap and input start addresses
  (each 8 bytes, little-endian), then 4 writable flags (rodata, stack, heap, input).

  Prints one line:  `vfy <error>`  when verifyProgram v3 rejects the text (exit 3), or
  `<outcome> <hex>` where hex is cu, pc, r0..r10 (8 bytes each, little-endian), then the stack, heap
  and input bytes of the final state: the same observation svm_run prints after its code byte.
  Fuel is toNat(cu) + 1, the fuel of the proved claim. Starts with no call frames and the default
  syscall handler (no syscall is reachable in the covered subset). Exit 1 on bad arguments.
-/
import LeanSvmJit.Sbpf
import LeanSvmJit.SbpfSem

open LeanSvmJit.Sbpf

def hexVal (c : Char) : Option Nat :=
  if '0' ≤ c ∧ c ≤ '9' then some (c.toNat - '0'.toNat)
  else if 'a' ≤ c ∧ c ≤ 'f' then some (c.toNat - 'a'.toNat + 10)
  else none

def unhex (s : String) : Option ByteArray := Id.run do
  let cs := s.toList.toArray
  if cs.size % 2 != 0 then return none
  let mut out := ByteArray.empty
  for i in [0:cs.size / 2] do
    match hexVal cs[2*i]!, hexVal cs[2*i+1]! with
    | some a, some b => out := out.push (UInt8.ofNat (a * 16 + b))
    | _, _ => return none
  return some out

def hexDigit (n : Nat) : Char := if n < 10 then Char.ofNat (48 + n) else Char.ofNat (87 + n)

def hex (bs : ByteArray) : String := Id.run do
  let mut s := ""
  for b in bs.toList do
    s := s.push (hexDigit (b.toNat / 16))
    s := s.push (hexDigit (b.toNat % 16))
  return s

def word (b : ByteArray) (at_ : Nat) : UInt64 := Id.run do
  let mut v : UInt64 := 0
  for i in [0:8] do
    v := v ||| ((b.get! (at_ + i)).toUInt64 <<< (8 * i).toUInt64)
  return v

def le8 (v : UInt64) : ByteArray := Id.run do
  let mut out := ByteArray.empty
  for i in [0:8] do
    out := out.push ((v >>> (8 * i).toUInt64) &&& 0xff).toUInt8
  return out

def outcomeName : ExitCode → String
  | .ok => "ok"
  | .outOfCompute => "out_of_compute"
  | .divByZeroOrOverflow => "div_by_zero_or_overflow"
  | .accessViolation => "access_violation"
  | .callDepthExceeded => "call_depth_exceeded"
  | .invalidCallTarget => "invalid_call_target"
  | .executionOverrun => "execution_overrun"
  | .syscallAbort => "syscall_abort"

def observe (st : VmState) : String :=
  let regs := (List.range 11).foldl (fun acc i => acc ++ le8 (st.regs[i]!)) ByteArray.empty
  hex (le8 st.cu.toUInt64 ++ le8 (UInt64.ofNat st.pc) ++ regs
    ++ st.mem.stack.data ++ st.mem.heap.data ++ st.mem.input.data)

def main (args : List String) : IO UInt32 := do
  match args.map unhex with
  | [some text, some h, some ro, some stk, some hp, some inp] =>
    if h.size != 140 then
      IO.eprintln "header must be 140 bytes"; return 1
    match verifyProgram .v3 text 0 with
    | .error e => IO.println s!"vfy {repr e}"; return 3
    | .ok prog =>
      let flag (k : Nat) : Bool := h.get! (136 + k) != 0
      let region (k : Nat) (d : ByteArray) : MemRegion := { vaddr := word h (104 + 8 * k), data := d, writable := flag k }
      let st : VmState := {
        regs := (List.range 11).toArray.map (fun i => word h (16 + 8 * i)),
        pc := (word h 8).toNat,
        cu := (word h 0).toInt64,
        frames := #[],
        mem := { rodata := region 0 ro, stack := region 1 stk, heap := region 2 hp, input := region 3 inp } }
      let fuel := st.cu.toInt.toNat + 1
      match runFuel prog defaultSyscallHandler fuel st with
      | .halt c st' => IO.println s!"{outcomeName c} {observe st'}"; return 0
      | .cont st' => IO.println s!"cont {observe st'}"; return 0
  | _ => IO.eprintln "usage: lean-oracle TEXT HEADER RODATA STACK HEAP INPUT (hex)"; return 1
