from skidl import *

# ============================================================
# Nets (power rails and ground domains)
# ============================================================
vin      = Net("VIN")       # 12 V primary input
gnd_pri  = Net("GND_PRI")   # Primary-side ground (NOT tied to secondary)
viso_pos = Net("VISO+")     # Isolated +15 V rail (gate-drive VDD)
viso_neg = Net("VISO-")     # Isolated -9 V rail  (gate-drive VEE)
viso_gnd = Net("GND_ISO")   # Isolated 0 V reference (gate-driver GND2)

# ============================================================
# Passive templates
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# ============================================================
# Isolated DC/DC converter (MGJ2D121505SC)
#   pin 1 = +VIN  -> 12 V input
#   pin 2 = -VIN  -> primary ground
#   pin 7 = +VOUT -> isolated +15 V
#   pin 6 = 0V    -> isolated 0 V reference
#   pin 5 = -VOUT -> isolated -9 V
# ============================================================
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u1[1] += vin
u1[2] += gnd_pri
u1[7] += viso_pos
u1[6] += viso_gnd
u1[5] += viso_neg

# ============================================================
# Primary-side decoupling (100 nF + 10 uF)
# ============================================================
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd_pri

c2 = C_0805(value="10uF")
c2[1] += vin
c2[2] += gnd_pri

# ============================================================
# Secondary +15 V rail decoupling (100 nF + 10 uF)
# ============================================================
c3 = C_0805(value="100nF")
c3[1] += viso_pos
c3[2] += viso_gnd

c4 = C_0805(value="10uF")
c4[1] += viso_pos
c4[2] += viso_gnd

# ============================================================
# Secondary -9 V rail decoupling (100 nF + 10 uF)
# ============================================================
c5 = C_0805(value="100nF")
c5[1] += viso_neg
c5[2] += viso_gnd

c6 = C_0805(value="10uF")
c6[1] += viso_neg
c6[2] += viso_gnd

ERC()
