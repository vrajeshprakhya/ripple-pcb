from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vin  = Net("VIN")       # 5V input
vref = Net("VREF")      # 3.3V precision reference output
gnd  = Net("GND")       # Ground

# ------------------------------------------------------------------
# REF3033 precision 3.3V voltage reference
#   Pin 1 = IN  (3.5V to 5.5V)
#   Pin 2 = OUT (3.3V)
#   Pin 3 = GND
# ------------------------------------------------------------------
u1 = Part("test", "REF3033", footprint="test:REF3033")
u1[1] += vin            # IN  -- driven through series resistor r1
u1[2] += vref           # OUT -- 3.3V reference output
u1[3] += gnd            # GND

# ------------------------------------------------------------------
# Input filtering: series resistor + bypass cap
# ------------------------------------------------------------------
r1 = Part("test", "R", value="1k", footprint="test:R_0805")
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")

vin += r1[1]            # VIN -> series resistor
r1[2] += u1[1]          # series resistor -> REF3033 IN
c1[1] += u1[1]          # bypass cap from IN to GND
c1[2] += gnd

# ------------------------------------------------------------------
# Input bulk decoupling (VIN to GND)
# ------------------------------------------------------------------
c2 = Part("test", "C", value="1uF", footprint="test:C_0805")
c2[1] += vin
c2[2] += gnd

# ------------------------------------------------------------------
# Output decoupling (OUT to GND)
# ------------------------------------------------------------------
c3 = Part("test", "C", value="100nF", footprint="test:C_0805")
c3[1] += u1[2]
c3[2] += gnd

c4 = Part("test", "C", value="1uF", footprint="test:C_0805")
c4[1] += u1[2]
c4[2] += gnd

ERC()
