from skidl import *

# ---------- Nets ----------
vin  = Net("VIN")     # 5V input
vref = Net("VREF")    # 3.3V precision reference output
gnd  = Net("GND")     # common ground

# ---------- Passive templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- REF3033 voltage reference ----------
# Pins: 1 = IN (supply_vdd), 2 = OUT, 3 = GND (supply_gnd)
u1 = Part("test", "REF3033", footprint="test:REF3033")

# ---------- Input: RC filter + decoupling ----------
# VIN -> R1 -> IN pin ; C1 (100nF) directly at IN pin to GND
r1 = R_0805(value="1k")
c1 = C_0805(value="100nF")

vin  += r1[1]
r1[2] += u1[1]        # IN
c1[1] += u1[1]        # decoupling at IN pin
c1[2] += gnd

# ---------- Ground ----------
u1[3] += gnd          # GND pin

# ---------- Output: decoupling at pin + RC filter to VREF ----------
# OUT pin -> C2 (100nF) to GND  (decoupling)
# OUT pin -> R2 (10R) -> VREF ; C3 (1uF) from VREF to GND (filtering)
r2 = R_0805(value="10")
c2 = C_0805(value="100nF")
c3 = C_0805(value="1uF")

u1[2] += c2[1]        # OUT pin
c2[2] += gnd          # decoupling at OUT pin

u1[2] += r2[1]        # series output resistor
r2[2] += vref         # VREF node
c3[1] += vref         # output filter cap
c3[2] += gnd

ERC()
