import BookProofs.AnchorCoherence

open BookProofs

def countRows : List String → List String
  | m :: gp :: gq :: ip :: iq :: rest =>
    let m := m.toNat!
    let gp := gp.toNat!
    let gq := gq.toNat!
    let ip := ip.toNat!
    let iq := iq.toNat!
    let p := residualStep m gp ip
    let q := residualStep m gq iq
    let pq := residualStep p gq iq
    let qp := residualStep q gp ip
    let row := s!"{decide (gp ≤ m)},{decide (gq ≤ p)},{pq},{decide (gq ≤ m)},{decide (gp ≤ q)},{qp}"
    row :: countRows rest
  | _ => []

def main (args : List String) : IO Unit := do
  for row in countRows args do
    IO.println row
