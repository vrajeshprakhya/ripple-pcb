from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vin  = Net("VIN")     # 5V input
vref = Net("VREF")    # 3.3V precision reference output
gnd  = Net("GND")     # Ground

# ------------------------------------------------------------------
# IC: REF3033 precision 3.3V voltage reference (SOT-23-3)
#   Pin 1 = IN  (supply 3.5V..5.5V)
#   Pin 2 = OUT (3.3V reference)
#   Pin 3 = GND
# ------------------------------------------------------------------
u1 = Part("test", "REF3033", footprint="test:REF3033")
u1[1] += vin      # IN  -> filtered supply
u1[2] += vref     # OUT -> VREF
u1[3] += gnd      # GND

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Input filtering: VIN -> R1 -> IN, with C1 (bulk) and C2 (local)
# ------------------------------------------------------------------
r1 = R_0805(value="100")     # series input resistor for RC filtering
r1[1] += vin
r1[2] += u1[1]               # IN pin

c1 = C_0805(value="100nF")   # bulk input decoupling VIN -> GND
c1[1] += vin
c1[2] += gnd

c2 = C_0805(value="100nF")   # local input decoupling / filter cap IN -> GND
c2[1] += u1[1]
c2[2] += gnd

# ------------------------------------------------------------------
# Output decoupling: VREF -> C3 -> GND
# ------------------------------------------------------------------
c3 = C_0805(value="100nF")   # output decoupling VREF -> GND
c3[1] += vref
c3[2] += gnd

ERC()
