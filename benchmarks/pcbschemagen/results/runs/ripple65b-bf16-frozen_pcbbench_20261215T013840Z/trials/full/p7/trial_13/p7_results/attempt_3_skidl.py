from skidl import *

# ---------------------------------------------------------------
# Nets
# ---------------------------------------------------------------
vin       = Net("VIN")        # Primary input, 12 V
gnd_pri   = Net("GND_PRI")    # Primary-side ground
viso_pos  = Net("VISO+")      # Isolated +15 V gate-drive rail
viso_neg  = Net("VISO-")      # Isolated -9 V gate-drive rail
gnd_sec   = Net("GND_SEC")    # Isolated secondary 0 V reference

# ---------------------------------------------------------------
# Isolated DC/DC converter (MGJ2D121505SC)
#   Pin 1: +VIN   -> primary +12 V
#   Pin 2: -VIN   -> primary ground
#   Pin 7: +VOUT  -> isolated +15 V  (VISO+)
#   Pin 6: 0V     -> isolated 0 V    (GND_SEC)
#   Pin 5: -VOUT  -> isolated -9 V   (VISO-)
# ---------------------------------------------------------------
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u1[1] += vin
u1[2] += gnd_pri
u1[7] += viso_pos
u1[6] += gnd_sec
u1[5] += viso_neg

# ---------------------------------------------------------------
# 100 nF decoupling capacitors (one per IC, primary and secondary)
# ---------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Primary-side decoupling: +VIN to GND_PRI
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd_pri

# Secondary-side decoupling: +VOUT to 0V (isolated)
c2 = C_0805(value="100nF")
c2[1] += viso_pos
c2[2] += gnd_sec

ERC()
