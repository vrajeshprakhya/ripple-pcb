from skidl import *

# ------------------------------------------------------------------
# Nets: primary domain, secondary domain, and the two isolated rails
# ------------------------------------------------------------------
vin       = Net("VIN")        # 12 V primary input
gnd_pri   = Net("GND_PRI")    # Primary-side ground (input reference)
viso_plus = Net("VISO+")      # Isolated +15 V rail
viso_minus= Net("VISO-")      # Isolated -9 V rail
gnd_sec   = Net("GND_SEC")    # Secondary 0 V reference (isolated)

# ------------------------------------------------------------------
# Isolated DC-DC converter: 12 V in -> +15 V / -9 V out
#   Pin 1: +VIN   Pin 2: -VIN   Pin 5: -VOUT   Pin 6: 0V   Pin 7: +VOUT
# ------------------------------------------------------------------
mgj = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
mgj[1] += vin          # Primary +VIN (12 V)
mgj[2] += gnd_pri      # Primary -VIN (primary ground)
mgj[5] += viso_minus   # Secondary -VOUT -> VISO- (-9 V)
mgj[6] += gnd_sec      # Secondary 0 V   -> isolated reference
mgj[7] += viso_plus    # Secondary +VOUT -> VISO+ (+15 V)

# ------------------------------------------------------------------
# Decoupling capacitors (100 nF) - one per supply pin of the IC
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Primary-side input decoupling: VIN <-> GND_PRI
c_pri = C_0805(value="100nF")
c_pri[1] += vin
c_pri[2] += gnd_pri

# Secondary +VDD decoupling: VISO+ <-> GND_SEC
c_sec_p = C_0805(value="100nF")
c_sec_p[1] += viso_plus
c_sec_p[2] += gnd_sec

# Secondary VEE decoupling: VISO- <-> GND_SEC
c_sec_n = C_0805(value="100nF")
c_sec_n[1] += viso_minus
c_sec_n[2] += gnd_sec

ERC()
