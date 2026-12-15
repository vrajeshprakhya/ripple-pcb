from skidl import *

# =========================================================
# Nets
# =========================================================
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")
gate = Net("GATE")

# =========================================================
# Templates
# =========================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# =========================================================
# Pass MOSFET: reverse-polarity protection switch
# BSC052N08NS5 pinout:
#   pins 1,2,3 = Source
#   pin  4     = Gate
#   pins 5,6,7,8,9 = Drain (9 = tab)
# =========================================================
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3] += vin          # All Source pins -> VIN
q1[4]       += gate         # Gate
q1[5, 6, 7, 8, 9] += vout   # All Drain pins -> VOUT

# =========================================================
# Gate voltage divider (R1: VOUT->gate, R2: gate->GND)
# At VIN=+12V: gate ~ 6V -> MOSFET ON
# At VIN=-12V: gate pulled low -> MOSFET OFF
# =========================================================
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")

vout += r1[1]
r1[2] += gate
gate += r2[1]
r2[2] += gnd

# =========================================================
# TVS / reverse-transient clamp (Schottky substitute)
# Anode -> GND, Cathode -> VIN. Conducts only when VIN < 0.
# =========================================================
d1 = Part("test", "D", footprint="test:D_SOD123")
d1[2] += gnd    # Anode (pin 2 = A) to GND
d1[1] += vin    # Cathode (pin 1 = K) to VIN

# =========================================================
# Indicator (diode substitute for LED) + current-limit resistor
# =========================================================
d2 = Part("test", "D", footprint="test:D_SOD123")
r3 = R_0805(value="1k")

vout += d2[2]   # Anode -> VOUT
d2[1] += r3[1]  # Cathode -> current-limit resistor
r3[2] += gnd    # Resistor -> GND

# =========================================================
# Output bypass / decoupling capacitor
# =========================================================
c1 = C_0805(value="100nF")
c1[1] += vout
c1[2] += gnd

ERC()
