from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vin  = Net("VIN")     # 12 V input rail
vout = Net("VOUT")    # 3.3 V regulated output rail
gnd  = Net("GND")     # common ground

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# LDO regulator: TLV1117-33 (fixed 3.3 V)
#   Pin 1 = ADJ/GND -> GND
#   Pin 2 = OUTPUT_1 -> VOUT
#   Pin 3 = INPUT    -> VIN
#   Pin 4 = OUTPUT_2 -> VOUT
# ------------------------------------------------------------------
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[1] += gnd
u1[2] += vout
u1[3] += vin
u1[4] += vout

# ------------------------------------------------------------------
# Input side: 100 nF decoupling + 10 uF bulk between VIN and GND
# ------------------------------------------------------------------
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

c2 = C_0805(value="10uF")
c2[1] += vin
c2[2] += gnd

# ------------------------------------------------------------------
# Output side: 100 nF decoupling + 10 uF bulk between VOUT and GND
# ------------------------------------------------------------------
c3 = C_0805(value="100nF")
c3[1] += vout
c3[2] += gnd

c4 = C_0805(value="10uF")
c4[1] += vout
c4[2] += gnd

ERC()
