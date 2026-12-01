# Changelog — sunholo/deontic

## 0.3.1

`interestDue` never returns negative interest. It passed its inputs unguarded to
`interestPerDiem` / `interestFor` / `floorPeriods`, whose `requires` demand a
non-negative principal, rate and lateness; `ailang verify` reported the call as
CALL MAY BREAK REQUIRES (witness `daysLate = -1`). With contracts unenforced at
runtime the callee computed negative interest instead:

- a direct call with `daysLate < 0` (a payment before its due day, passed as a raw
  `payDay - dueDay`) returned −136 per-diem / −2000 period-model on 100000;
- a negative obligation price (`initState` or `AmendPrice`) or a negative policy
  `ratePct` reached through `report` as negative interest, flipping the net
  settlement to `Vendor pays Client`.

A payment that is not late (`daysLate <= 0`), a non-positive principal, or a
non-positive period rate now accrues `0`. `report` already clamped lateness with
`daysLateAt`, so every in-range figure is unchanged. Three regression tests added.

Earlier versions are described in README.md.
