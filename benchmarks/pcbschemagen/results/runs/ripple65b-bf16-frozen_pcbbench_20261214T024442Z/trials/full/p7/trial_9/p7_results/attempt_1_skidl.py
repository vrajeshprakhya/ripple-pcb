from skidl import *

# ---------- Nets ----------
vin      = Net("VIN")        # 12 V input
gnd_pri  = Net("GND_PRI")    # Primary-side ground (input return)
viso_pos = Net("VISO+")      # Isolated +15 V output
viso_neg = Net("VISO-")      # Isolated -9 V output
gnd_sec  = Net("GND_SEC")    # Isolated secondary 0 V reference

# ---------- Isolated DC/DC converter ----------
# MGJ2D121505SC pinout:
#   1 = +VIN, 2 = -VIN, 5 = -VOUT, 6 = 0V, 7 = +VOUT
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")

# Primary side
u1[1] += vin                 # Primary +VIN (12 V)
u1[2] += gnd_pri             # Primary -VIN (primary ground)

# Secondary side
u1[7] += viso_pos            # Secondary +VOUT -> VISO+ (+15 V)
u1[6] += gnd_sec             # Secondary 0V   -> GND_SEC (isolated reference)
u1[5] += viso_neg            # Secondary -VOUT -> VISO- (-9 V)

# ---------- Decoupling capacitors (100nF per supply pin pair) ----------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Primary-side decoupling: VIN <-> GND_PRI
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd_pri

# Secondary +15V decoupling: VISO+ <-> GND_SEC
c2 = C_0805(value="100nF")
c2[1] += viso_pos
c2[2] += gnd_sec

# Secondary -9V decoupling: VISO- <-> GND_SEC
c3 = C_0805(value="100nF")
c3[1] += viso_neg
c3[2] += gnd_sec

ERC()
