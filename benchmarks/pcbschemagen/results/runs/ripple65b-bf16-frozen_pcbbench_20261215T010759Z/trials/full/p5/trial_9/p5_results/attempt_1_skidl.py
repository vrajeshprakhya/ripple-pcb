from skidl import *

# Nets
vin  = Net("VIN")
vout = Net("VOUT")
vdd  = Net("VDD")     # 3.3 V regulated rail (same as VOUT)
gnd  = Net("GND")

# LDO regulator
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[3] += vin          # INPUT  -> 12 V in
u1[1] += gnd          # ADJ/GND -> ground reference (fixed 3.3 V)
u1[2] += vdd          # OUTPUT_1
u1[4] += vdd          # OUTPUT_2 (paralleled for current sharing)

# Output rail is the regulated 3.3 V
vdd += vout

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Input decoupling (100 nF close to LDO input)
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

# Output decoupling / stability (100 nF)
c2 = C_0805(value="100nF")
c2[1] += vout
c2[2] += gnd

# Output bulk capacitor (10 uF) for transient response
c3 = C_0805(value="10uF")
c3[1] += vout
c3[2] += gnd

# Output bleed resistor (10k) to discharge rail when input removed
r1 = R_0805(value="10k")
r1[1] += vout
r1[2] += gnd

ERC()
