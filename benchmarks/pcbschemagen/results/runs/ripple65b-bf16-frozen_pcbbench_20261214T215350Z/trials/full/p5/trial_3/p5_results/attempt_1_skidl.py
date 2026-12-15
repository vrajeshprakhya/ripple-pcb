from skidl import *

# Nets
vin  = Net("VIN")
vout = Net("VOUT")
vdd  = Net("VDD")   # internal supply reference (not used as separate rail here)
gnd  = Net("GND")

# Capacitor templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- LDO regulator ---
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[3] += vin        # INPUT  = 12 V
u1[1] += gnd        # ADJ/GND = ground reference
u1[2] += vout       # OUTPUT_1 = 3.3 V rail
u1[4] += vout       # OUTPUT_2 = 3.3 V rail (paralleled)

# --- Input side: bulk + decoupling ---
c3 = C_0805(value="10uF")   # bulk input
c3[1] += vin
c3[2] += gnd

c1 = C_0805(value="100nF")  # decoupling at input pin
c1[1] += vin
c1[2] += gnd

# --- Output side: bulk + decoupling ---
c4 = C_0805(value="10uF")   # bulk output
c4[1] += vout
c4[2] += gnd

c2 = C_0805(value="100nF")  # decoupling at output pins
c2[1] += vout
c2[2] += gnd

ERC()
