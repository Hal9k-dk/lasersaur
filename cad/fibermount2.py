import cadquery as cq
from ocp_vscode import show

w = 40
h = 15
th = 3
edge = 3
mw = 5
mcc = w + mw
md = 5
mh = 2

res = (cq.Workplane("XY")
       .tag("bot")
       .box(w + 3 * mw, h, th, centered=(True, True, False))
      )

block = (cq.Workplane("XY")
       .box(w-2*edge, h-2*edge, 2*th, centered=(True, True, False))
       .edges("|Z")
       .fillet(2)
       )

res = res - block

# magnet holes
res = (res
       .workplaneFromTagged("bot")
       .rarray(mcc, 1, 2, 1)
       .circle(md/2)
       .cutBlind(mh)
       )

show(res)
res.export("fibermount2.step")
