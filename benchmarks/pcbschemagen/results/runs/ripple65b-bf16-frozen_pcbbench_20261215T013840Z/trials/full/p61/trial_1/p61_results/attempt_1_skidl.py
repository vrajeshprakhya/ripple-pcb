from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")
gate = Net("GATE")

# ------------------------------------------------------------------
# TVS / reverse-polarity clamp
# Schottky anode -> VIN, cathode -> GND
# ------------------------------------------------------------------
d_tvs = Part("test", "D", footprint="test:D_SOD123")
d_tvs[1] += vin      # Anode
d_tvs[2] += gnd      # Cathode

# ------------------------------------------------------------------
# Main pass switch (P-MOSFET high-side)
# Source -> VIN, Drain -> VOUT, Gate -> divider
# ------------------------------------------------------------------
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3] += vin        # Source pins (1,2,3)
q1[5, 6, 7, 8, 9] += vout # Drain pins (5,6,7,8,9)
q1[4] += gate             # Gate pin

# ------------------------------------------------------------------
# Gate voltage divider (10k / 10k)
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_gate_hi = R_0805(value="10k")
r_gate_lo = R_0805(value="10k")

vin += r_gate_hi[1]
r_gate_hi[2] += gate
gate += r_gate_lo[1]
r_gate_lo[2] += gnd

# ------------------------------------------------------------------
# Indicator LED with current-limiting resistor
# VOUT -> 1k -> LED -> GND
# ------------------------------------------------------------------
d_led = Part("test", "D", footprint="test:D_SOD123")
r_led = R_0805(value="1k")

vout += r_led[1]
r_led[2] += d_led[1]   # Anode
d_led[2] += gnd        # Cathode

# ------------------------------------------------------------------
# Decoupling / bulk capacitors
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

c_in = C_0805(value="100nF")
vin += c_in[1]
c_in[2] += gnd

c_bulk = C_0805(value="10uF")
vout += c_bulk[1]
c_bulk[2] += gnd

ERC()
