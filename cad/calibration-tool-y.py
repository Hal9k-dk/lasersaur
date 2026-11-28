from pathlib import Path
from build123d import *
from ocp_vscode import *
from pathlib import Path
from epilogue import *

# part that goes into profile
r1 = 6.2
l1 = 20
s1 = 20
sw1 = 2
# upper part
r2 = 7.5
l2 = 20
s2 = 10
sw2 = 0.5

with BuildPart() as p:
    # lower part
    with BuildSketch():
        Circle(radius=r1)
    extrude(amount=l1)
    # upper part
    with BuildSketch(last_z(p)):
        Circle(radius=r2)
    extrude(amount=l2)
    # lower part slits
    with BuildSketch(Plane.XY):
        Rectangle(2*r1, sw1)
    extrude(amount=s1, mode=Mode.SUBTRACT)
    with BuildSketch(Plane.XY):
        Rectangle(sw1, 2*r1)
    extrude(amount=s1, mode=Mode.SUBTRACT)
    # upper part slit
    with BuildSketch(Plane.XY.offset(l1+l2)):
        Rectangle(2*r2, sw2)
    extrude(amount=-s2, mode=Mode.SUBTRACT)
    filletz(p, 1)
    
show(p)

export_step(p.part, f'{Path(__file__).stem}.step')

