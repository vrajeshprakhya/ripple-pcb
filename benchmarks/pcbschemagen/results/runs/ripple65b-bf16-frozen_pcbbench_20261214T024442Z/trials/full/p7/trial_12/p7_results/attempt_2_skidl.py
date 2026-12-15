from skidl import *

# ============================================================
#  Isolated DC-DC module: 12V in -> +15V / -9V isolated rails
#  Core: MGJ2D121505SC (isolated DC/DC, +15V/0V/-9V outputs)
# ============================================================

# ---------------- Nets ----------------
vin      = Net("VIN")       # 12V primary input
gnd_pri  = Net("GND_PRI")   # primary-side ground
viso_p   = Net("VISO+")     # isolated +15V rail
viso_n   = Net("VISO-")     # isolated -9V rail
gnd_sec  = Net("GND_SEC")   # isolated 0V reference (secondary ground)

# ---------------- Isolated DC/DC converter ----------------
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u1[1] += vin        # +VIN  -> primary +12V
u1[2] += gnd_pri    # -VIN  -> primary ground
u1[5] += viso_n     # -VOUT -> isolated -9V rail
u1[6] += gnd_sec    # 0V    -> isolated 0V reference
u1[7] += viso_p     # +VOUT -> isolated +15V rail

# ---------------- Decoupling capacitors ----------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Primary-side decoupling: VIN <-> GND_PRI
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd_pri

# Secondary +15V rail decoupling: VISO+ <-> GND_SEC
c2 = C_0805(value="100nF")
c2[1] += viso_p
c2[2] += gnd_sec

# Secondary -9V rail decoupling: VISO- <-> GND_SEC
c3 = C_0805(value="100nF")
c3[1] += viso_n
c3[2] += gnd_sec

ERC()
