import cadquery as cq
from ocp_vscode import show

w = 40
h = 15
th = 10
edge = 3
mw = 5.1
mcc = w + mw
md = 5
mh = 2

res = (cq.Workplane("XY")
       .tag("bot")
       .box(w + 3 * mw, h, th, centered=(True, True, False))
       .edges(">Z or |Z")
       .fillet(2)
      )

hd = 7
res = (res
       .workplaneFromTagged("bot")
       .rarray(hd, 1, 5, 1)
       .circle(2/2)
       .cutThruAll()
       .workplaneFromTagged("bot")
       .transformed(offset=(2*hd, 0, 0))
       .circle(3/2)
       .cutThruAll()
       )

# magnet holes
res = (res
       .workplaneFromTagged("bot")
       .rarray(mcc, 1, 2, 1)
       .circle(md/2)
       .cutBlind(mh)
       .workplaneFromTagged("bot")
       .rarray(mcc, 1, 2, 1)
       .circle(2.5/2)
       .cutThruAll()
       )

show(res)
res.export("fibermount3.step")
