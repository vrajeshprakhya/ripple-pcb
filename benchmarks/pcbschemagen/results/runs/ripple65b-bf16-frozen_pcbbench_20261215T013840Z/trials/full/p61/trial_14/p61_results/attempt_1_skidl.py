from skidl import *

# =====================
# Nets
# =====================
vin   = Net("VIN")
vout  = Net("VOUT")
gnd   = Net("GND")
gate  = Net("GATE")

# =====================
# TVS protection on VIN (bidirectional clamp)
# =====================
# Positive clamp: anode to GND, cathode to VIN
tvs_pos = Part("test", "D", footprint="test:D_SOD123")
tvs_pos[1] += gnd
tvs_pos[2] += vin

# Negative clamp: anode to VIN, cathode to GND
tvs_neg = Part("test", "D", footprint="test:D_SOD123")
tvs_neg[1] += vin
tvs_neg[2] += gnd

# =====================
# P-MOSFET reverse polarity protection switch
# Source -> VIN, Drain -> VOUT, Gate -> divider
# =====================
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1,2,3] += vin          # Source pins
q1[5,6,7,8,9] += vout     # Drain pins
q1[4] += gate             # Gate

# =====================
# Gate voltage divider (R1: VIN->GATE, R2: GATE->GND)
# =====================
r1 = Part("test", "R", value="10k", footprint="test:R_0805")
r2 = Part("test", "R", value="10k", footprint="test:R_0805")
vin  += r1[1]
r1[2] += gate
gate += r2[1]
r2[2] += gnd

# =====================
# Indicator LED with current limiting resistor
# =====================
led = Part("test", "D", footprint="test:D_SOD123")
r_led = Part("test", "R", value="1k", footprint="test:R_0805")
vout += r_led[1]
r_led[2] += led[1]        # Anode
led[2] += gnd             # Cathode

# =====================
# Decoupling capacitors
# =====================
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vin
c1[2] += gnd

c2 = Part("test", "C", value="100nF", footprint="test:C_0805")
c2[1] += vout
c2[2] += gnd

ERC()
