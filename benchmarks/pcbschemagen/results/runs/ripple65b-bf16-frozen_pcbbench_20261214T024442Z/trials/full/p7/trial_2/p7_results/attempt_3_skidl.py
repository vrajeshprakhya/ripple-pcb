from skidl import *

# ---------------------------------------------------------------
# Nets
# ---------------------------------------------------------------
# Primary (non-isolated) domain
vin     = Net("VIN")        # 12 V input
gnd_pri = Net("GND_PRI")    # Primary ground reference

# Secondary (isolated) domain
viso_pos = Net("VISO+")     # Isolated +15 V rail
viso_neg = Net("VISO-")     # Isolated -9 V rail
gnd_sec  = Net("GND_SEC")   # Isolated 0 V reference (secondary ground)

# ---------------------------------------------------------------
# Isolated DC-DC converter (12 V in -> +15 V / 0 V / -9 V out)
# Purpose-built for isolated gate-driver secondary supplies.
# ---------------------------------------------------------------
uvo1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")

# Primary side
uvo1[1] += vin        # +VIN  (12 V input)
uvo1[2] += gnd_pri    # -VIN  (primary ground)

# Secondary side
uvo1[7] += viso_pos   # +VOUT -> +15 V isolated rail
uvo1[6] += gnd_sec    # 0V    -> isolated ground reference
uvo1[5] += viso_neg   # -VOUT -> -9 V isolated rail

# ---------------------------------------------------------------
# Decoupling capacitors (100 nF on every supply pair)
# ---------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Primary input decoupling
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd_pri

# Secondary +15 V rail decoupling
c2 = C_0805(value="100nF")
c2[1] += viso_pos
c2[2] += gnd_sec

# Secondary -9 V rail decoupling
c3 = C_0805(value="100nF")
c3[1] += viso_neg
c3[2] += gnd_sec

ERC()
