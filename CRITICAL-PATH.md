# Critical path (estimate)

Estimated from the import graph with **lines of code** as the weight (`python critpath.py`). The real path (35 modules, ~573 s per AGENTS.md) can differ: run `critpath.py build.log` at home for exact times.

```
critical path: 46 modules, total 25162 lines
      89 lines  src/Lib/Speed.lean
     930 lines  src/Lib/Adelic/Adeles/Basic.lean
     406 lines  src/Lib/Adelic/Adeles/AdditiveCharacter.lean
     458 lines  src/Lib/Adelic/Unitary/Defs.lean
     675 lines  src/Lib/Adelic/Adeles/StrongApproximation.lean
     365 lines  src/Lib/ClassField/Places/Ideles.lean
     505 lines  src/Lib/Adelic/Adeles/IdeleModulus.lean
     663 lines  src/Lib/Adelic/Witt/WittTheorem.lean
     470 lines  src/Lib/Adelic/Unitary/ComponentsAndBlockSums.lean
     338 lines  src/Lib/General/LinearAlgebra/PartnerAlgebra.lean
     109 lines  src/Lib/Adelic/Unitary/GramMatrix.lean
     135 lines  src/Lib/Weil/Construction/WeilData.lean
     401 lines  src/Lib/Adelic/Adeles/LocalFactors.lean
     823 lines  src/Lib/Weil/Construction/FiniteMultiplier.lean
     438 lines  src/Lib/Weil/Construction/FiniteCocycle.lean
     918 lines  src/Lib/Weil/Construction/AdelicRepresentation.lean
    1036 lines  src/Lib/Weil/MixedModel/IsotropicSplitting.lean
     637 lines  src/Lib/Weil/MixedModel/RealTheta.lean
     705 lines  src/Lib/Weil/MixedModel/ZeroTerm.lean
     565 lines  src/Lib/Weil/MixedModel/ThetaInvariance.lean
     629 lines  src/Lib/Weil/DualPair/WeilAction.lean
     468 lines  src/Lib/Weil/DualPair/ThetaLiftConvergence.lean
     874 lines  src/Lib/Weil/Lift.lean
     645 lines  src/Lib/Weil/Unramified/HeckeTransfer.lean
     886 lines  src/Lib/SiegelWeil/Formula/LagrangianZeroTerms.lean
     794 lines  src/Lib/SiegelWeil/Formula/WeilRange.lean
     608 lines  src/Lib/SiegelWeil/RallisInner/Doubling.lean
     123 lines  src/Lib/SiegelWeil/RallisInner/VacuumSummability.lean
     415 lines  src/Lib/SiegelWeil/UnramifiedSeries/RallisSeries.lean
     913 lines  src/Lib/SiegelWeil/RallisInner/SharpData.lean
     473 lines  src/Lib/GaloisRep/Main/ThetaLift.lean
     728 lines  src/Lib/GaloisRep/Main/AllRanks.lean
     694 lines  src/Lib/GaloisRep/LocalGlobal/IwahoriCompatibility.lean
     386 lines  src/Lib/GaloisRep/LocalGlobal/LabelCompatibility.lean
     604 lines  src/New/Congruences/GaloisRepresentations/SelmerHypotheses.lean
     645 lines  src/New/Congruences/GaloisRepresentations/AttachedRepresentations.lean
     802 lines  src/New/Congruences/GaloisRepresentations/RowsAndColumnsFromLabels.lean
     931 lines  src/New/Congruences/FirstOrder/TraceRelations.lean
     397 lines  src/New/Congruences/FirstOrder/RibetElement.lean
    1252 lines  src/New/Congruences/FirstOrder/DenominatorBound.lean
     515 lines  src/New/Congruences/FitTwistsExist.lean
     261 lines  src/New/Determinant/Twist/LongForms.lean
     143 lines  src/New/Reduction/MainInequality.lean
     259 lines  src/New/Reduction/OneSidedBound.lean
      32 lines  src/New/Main.lean
      19 lines  src/Main.lean
```

## Heaviest tactic use in these files

| File | simp | grind | aesop | nlinarith/positivity/field_simp |
|---|---|---|---|---|
| `src/Lib/Weil/MixedModel/IsotropicSplitting.lean` | 135 | 2 | 4 | 0 |
| `src/Lib/Adelic/Adeles/Basic.lean` | 101 | 5 | 6 | 0 |
| `src/Lib/Weil/Construction/FiniteMultiplier.lean` | 97 | 7 | 0 | 0 |
| `src/Lib/SiegelWeil/Formula/LagrangianZeroTerms.lean` | 84 | 0 | 0 | 9 |
| `src/Lib/SiegelWeil/RallisInner/SharpData.lean` | 78 | 4 | 1 | 1 |
| `src/Lib/Adelic/Adeles/StrongApproximation.lean` | 77 | 0 | 0 | 1 |
| `src/Lib/Weil/MixedModel/ZeroTerm.lean` | 75 | 4 | 0 | 0 |
| `src/Lib/GaloisRep/LocalGlobal/IwahoriCompatibility.lean` | 75 | 1 | 0 | 0 |
| `src/Lib/Weil/Construction/AdelicRepresentation.lean` | 73 | 4 | 0 | 0 |
| `src/Lib/Adelic/Witt/WittTheorem.lean` | 68 | 5 | 1 | 0 |
| `src/Lib/Weil/MixedModel/ThetaInvariance.lean` | 66 | 0 | 0 | 2 |
| `src/Lib/Adelic/Unitary/ComponentsAndBlockSums.lean` | 65 | 12 | 4 | 0 |
| `src/New/Congruences/GaloisRepresentations/RowsAndColumnsFromLabels.lean` | 63 | 0 | 0 | 0 |
| `src/New/Congruences/FirstOrder/TraceRelations.lean` | 63 | 0 | 0 | 0 |
| `src/Lib/SiegelWeil/Formula/WeilRange.lean` | 63 | 0 | 0 | 1 |
| `src/Lib/Adelic/Adeles/IdeleModulus.lean` | 62 | 0 | 0 | 1 |
| `src/Lib/Weil/Unramified/HeckeTransfer.lean` | 59 | 0 | 0 | 2 |
| `src/Lib/Weil/DualPair/WeilAction.lean` | 56 | 0 | 0 | 0 |
| `src/Lib/SiegelWeil/RallisInner/Doubling.lean` | 53 | 1 | 0 | 1 |
| `src/New/Congruences/GaloisRepresentations/AttachedRepresentations.lean` | 50 | 4 | 0 | 0 |
| `src/Lib/Weil/DualPair/ThetaLiftConvergence.lean` | 50 | 0 | 0 | 0 |
| `src/Lib/Adelic/Unitary/Defs.lean` | 49 | 0 | 1 | 0 |
| `src/Lib/Weil/Lift.lean` | 48 | 3 | 0 | 0 |
| `src/Lib/ClassField/Places/Ideles.lean` | 42 | 0 | 2 | 1 |
| `src/New/Congruences/FirstOrder/DenominatorBound.lean` | 41 | 0 | 0 | 0 |
| `src/Lib/Adelic/Adeles/AdditiveCharacter.lean` | 40 | 3 | 3 | 1 |
| `src/Lib/Adelic/Adeles/LocalFactors.lean` | 39 | 0 | 0 | 0 |
| `src/Lib/GaloisRep/Main/AllRanks.lean` | 36 | 3 | 3 | 1 |
| `src/Lib/Weil/Construction/FiniteCocycle.lean` | 35 | 2 | 0 | 3 |
| `src/Lib/GaloisRep/Main/ThetaLift.lean` | 34 | 4 | 0 | 0 |
| `src/Lib/SiegelWeil/UnramifiedSeries/RallisSeries.lean` | 32 | 0 | 0 | 0 |
| `src/Lib/GaloisRep/LocalGlobal/LabelCompatibility.lean` | 28 | 0 | 0 | 0 |
| `src/Lib/Weil/MixedModel/RealTheta.lean` | 23 | 0 | 0 | 0 |
| `src/Lib/General/LinearAlgebra/PartnerAlgebra.lean` | 23 | 0 | 0 | 0 |
| `src/New/Congruences/GaloisRepresentations/SelmerHypotheses.lean` | 21 | 5 | 0 | 0 |
| `src/New/Congruences/FirstOrder/RibetElement.lean` | 17 | 0 | 0 | 0 |
| `src/New/Congruences/FitTwistsExist.lean` | 16 | 1 | 0 | 3 |
| `src/Lib/Adelic/Unitary/GramMatrix.lean` | 14 | 0 | 0 | 0 |
| `src/Lib/SiegelWeil/RallisInner/VacuumSummability.lean` | 9 | 0 | 0 | 0 |
| `src/Lib/Weil/Construction/WeilData.lean` | 6 | 1 | 0 | 1 |
| `src/New/Determinant/Twist/LongForms.lean` | 5 | 0 | 0 | 2 |
| `src/New/Reduction/MainInequality.lean` | 4 | 0 | 0 | 0 |
| `src/New/Reduction/OneSidedBound.lean` | 2 | 0 | 0 | 6 |
| `src/New/Main.lean` | 1 | 1 | 0 | 0 |
| `src/Main.lean` | 0 | 0 | 0 | 0 |
