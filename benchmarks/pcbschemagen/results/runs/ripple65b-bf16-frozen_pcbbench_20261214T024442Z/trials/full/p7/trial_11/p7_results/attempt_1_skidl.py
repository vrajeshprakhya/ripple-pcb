from skidl import *

# ============================================================
# Isolated DC-DC module: 12V in -> isolated +15V / -9V out
# ============================================================

# ---------------- Nets ----------------
vin      = Net("VIN")        # 12V primary input
gnd_pri  = Net("GND_PRI")    # Primary-side ground (input reference)
gnd_sec  = Net("GND_SEC")    # Isolated secondary ground (0V reference)
viso_pos = Net("VISO+")      # Isolated +15V output rail
viso_neg = Net("VISO-")      # Isolated -9V output rail

# ---------------- Isolated DC/DC converter ----------------
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u1[1] += vin        # Primary +VIN  (12V)
u1[2] += gnd_pri    # Primary -VIN  (primary ground)
u1[5] += viso_neg   # Secondary -VOUT (-9V)
u1[6] += gnd_sec    # Secondary 0V    (isolated ground reference)
u1[7] += viso_pos   # Secondary +VOUT (+15V)

# ---------------- Passive templates ----------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Primary-side HF decoupling: +VIN <-> -VIN
c1 = C_0805(value="100nF")
c1[1] += u1[1]
c1[2] += u1[2]

# Secondary +VOUT <-> 0V HF decoupling
c2 = C_0805(value="100nF")
c2[1] += u1[7]
c2[2] += u1[6]

# Secondary -VOUT <-> 0V HF decoupling
c3 = C_0805(value="100nF")
c3[1] += u1[5]
c3[2] += u1[6]

# Input bulk decoupling on 12V rail
c4 = C_0805(value="10uF")
c4[1] += vin
c4[2] += gnd_pri

# Bulk decoupling on +15V rail
c5 = C_0805(value="10uF")
c5[1] += viso_pos
c5[2] += gnd_sec

# Bulk decoupling on -9V rail
c6 = C_0805(value="10uF")
c6[1] += viso_neg
c6[2] += gnd_sec

ERC()
