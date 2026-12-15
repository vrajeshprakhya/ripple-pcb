from skidl import *

# ---------- Nets ----------
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")
gate = Net("GATE")

# ---------- Pass MOSFET (reverse-polarity protection switch) ----------
# BSC052N08NS5: pins 1,2,3 = Source ; pin 4 = Gate ; pins 5,6,7,8,9 = Drain
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3] += vout          # Source pins -> VOUT (load side)
q1[4]       += gate          # Gate
q1[5, 6, 7, 8, 9] += vin     # Drain pins -> VIN (input side)

# ---------- Gate voltage divider ----------
# R1: VIN -> Gate ; R2: Gate -> GND  (10k / 10k => Vg = VIN/2 in normal polarity)
r1 = Part("test", "R", value="10k", footprint="test:R_0805")
r2 = Part("test", "R", value="10k", footprint="test:R_0805")
vin += r1[1]
r1[2] += q1[4]
q1[4] += r2[1]
r2[2] += gnd

# ---------- TVS / reverse-transient clamp ----------
# Schottky: pin 1 = Anode (K), pin 2 = Cathode (A)
# Anode -> GND, Cathode -> VIN : conducts only on negative VIN spikes
d1 = Part("test", "D", footprint="test:D_SOD123")
d1[1] += gnd
d1[2] += vin

# ---------- Indicator LED with current-limiting resistor ----------
# VOUT -> R3 -> D2(anode) ; D2(cathode) -> GND
r3 = Part("test", "R", value="1k", footprint="test:R_0805")
d2 = Part("test", "D", footprint="test:D_SOD123")
vout += r3[1]
r3[2] += d2[1]
d2[2] += gnd

# ---------- Output decoupling ----------
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vout
c1[2] += gnd

ERC()
