from skidl import *

# ------------------------------------------------------------------
# Nets: three isolated domains (primary + isolated secondary rails)
# ------------------------------------------------------------------
vin      = Net("VIN")        # 12 V primary input
gnd_pri  = Net("GND_PRI")    # Primary-side ground (input return)
viso_p   = Net("VISO+")      # Isolated +15 V rail
viso_n   = Net("VISO-")      # Isolated -9 V rail
viso_gnd = Net("GND_ISO")    # Isolated 0 V reference

# ------------------------------------------------------------------
# Isolated DC/DC: 12 V in -> +15 V / 0 V / -9 V out
#   Pin 1: +VIN   Pin 2: -VIN
#   Pin 5: -VOUT  Pin 6: 0V    Pin 7: +VOUT
# ------------------------------------------------------------------
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u1[1] += vin                 # Primary +VIN
u1[2] += gnd_pri             # Primary -VIN (ground)
u1[5] += viso_n              # Secondary -VOUT  -> VISO- (-9V)
u1[6] += viso_gnd            # Secondary 0V     -> isolated reference
u1[7] += viso_p              # Secondary +VOUT  -> VISO+ (+15V)

# ------------------------------------------------------------------
# Decoupling capacitors (100nF HF + 10uF bulk) on every supply pair
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Primary input decoupling: +VIN to -VIN
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd_pri

c2 = C_0805(value="10uF")
c2[1] += vin
c2[2] += gnd_pri

# Secondary +VOUT decoupling: +15V to 0V
c3 = C_0805(value="100nF")
c3[1] += viso_p
c3[2] += viso_gnd

c4 = C_0805(value="10uF")
c4[1] += viso_p
c4[2] += viso_gnd

# Secondary -VOUT decoupling: -9V to 0V
c5 = C_0805(value="100nF")
c5[1] += viso_n
c5[2] += viso_gnd

c6 = C_0805(value="10uF")
c6[1] += viso_n
c6[2] += viso_gnd

ERC()
