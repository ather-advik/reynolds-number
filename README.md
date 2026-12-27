# reynolds-number

Compute Reynolds number and classify flow as laminar, transitional, or turbulent using common pipe-flow cutoffs.

## Python API

```python
from reynolds_number import solve
reynolds_number, regime = solve(density, velocity, diameter, viscosity)
```

Inputs use SI units: density in kg/m³, velocity in m/s, diameter in m, and dynamic viscosity in Pa·s. The result is the dimensionless Reynolds number and a regime label. The velocity magnitude is used. The cutoffs are `< 2300` laminar, `< 4000` transitional, and otherwise turbulent.

```python
from reynolds_number import solve
print(solve(1000, 2, 0.05, 0.001))  # (100000.0, 'turbulent')
```

Density, diameter, and viscosity must be positive. This is a basic pipe-flow heuristic, not a geometry-specific flow solver.

## Tests

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```
