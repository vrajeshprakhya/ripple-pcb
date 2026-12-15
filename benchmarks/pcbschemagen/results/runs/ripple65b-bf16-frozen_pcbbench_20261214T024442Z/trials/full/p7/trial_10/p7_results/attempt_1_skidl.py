from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vin       = Net("VIN")        # 12 V primary input
gnd_pri   = Net("GND_PRI")    # Primary-side ground (input return)
viso_plus = Net("VISO+")      # Isolated +15 V output
viso_minus= Net("VISO-")      # Isolated -9 V output
gnd_sec   = Net("GND_SEC")    # Secondary 0 V reference (isolated)

# ------------------------------------------------------------------
# Isolated DC/DC converter: 12 V in -> isolated +15 V / 0 V / -9 V out
# ------------------------------------------------------------------
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u1[1] += vin            # +VIN  (primary positive input)
u1[2] += gnd_pri        # -VIN  (primary negative input)
u1[5] += viso_minus     # -VOUT (secondary -9 V rail)
u1[6] += gnd_sec        # 0V    (secondary ground reference)
u1[7] += viso_plus      # +VOUT (secondary +15 V rail)

# ------------------------------------------------------------------
# Decoupling capacitors (100 nF for each supply pair)
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Input decoupling: VIN <-> GND_PRI
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd_pri

# Positive output decoupling: VISO+ <-> GND_SEC
c2 = C_0805(value="100nF")
c2[1] += viso_plus
c2[2] += gnd_sec

# Negative output decoupling: VISO- <-> GND_SEC
c3 = C_0805(value="100nF")
c3[1] += viso_minus
c3[2] += gnd_sec

ERC()
