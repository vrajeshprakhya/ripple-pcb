from skidl import *

# ---- Nets ----
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")
gate_div = Net("GATE_DIV")

# ---- Pass MOSFET (reverse-polarity protection switch) ----
# BSC052N08NS5: pins 1,2,3 = Source ; pin 4 = Gate ; pins 5,6,7,8,9 = Drain
u1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
u1[1, 2, 3] += vout        # Sources -> VOUT (output side)
u1[4]       += gate_div    # Gate    -> divider midpoint
u1[5, 6, 7, 8, 9] += vin   # Drains  -> VIN (input side)

# ---- Gate voltage divider ----
# r1: VOUT -> gate_div ; r2: gate_div -> GND
r1 = Part("test", "R", value="100k", footprint="test:R_0805")
r2 = Part("test", "R", value="100k", footprint="test:R_0805")
vout     += r1[1]
r1[2]    += gate_div
gate_div += r2[1]
r2[2]    += gnd

# ---- TVS / transient clamp (Schottky from VIN to GND) ----
d1 = Part("test", "D", footprint="test:D_SOD123")
vin += d1[1]   # Anode  -> VIN
d1[2] += gnd   # Cathode -> GND

# ---- Output decoupling ----
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
vout += c1[1]
c1[2] += gnd

# ---- Indicator branch (LED + current-limit resistor) ----
r3 = Part("test", "R", value="1k", footprint="test:R_0805")
vout += r3[1]
r3[2] += gnd

ERC()
