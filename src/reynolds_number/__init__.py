from __future__ import annotations

def solve(density,velocity,diameter,viscosity):
    if min(density,diameter,viscosity)<=0: raise ValueError("positive fluid properties required")
    re=density*abs(velocity)*diameter/viscosity
    return re,"laminar" if re<2300 else "transitional" if re<4000 else "turbulent"
