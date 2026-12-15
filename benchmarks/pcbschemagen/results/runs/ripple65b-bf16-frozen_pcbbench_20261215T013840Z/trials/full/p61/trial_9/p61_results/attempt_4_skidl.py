from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vin   = Net("VIN")
vout  = Net("VOUT")
gnd   = Net("GND")
gate  = Net("GATE")

# ------------------------------------------------------------------
# TVS protection diode on the input rail
# Anode -> GND, Cathode -> VIN (clamps negative transients)
# ------------------------------------------------------------------
d1 = Part("test", "D", footprint="test:D_SOD123")
d1[1] += gnd    # pin 1 = K (anode) -> GND
d1[2] += vin    # pin 2 = A (cathode) -> VIN

# ------------------------------------------------------------------
# Main pass MOSFET for reverse-polarity protection
# Source (pins 1,2,3) -> VIN ; Drain (pins 5,6,7,8,9) -> VOUT
# Gate (pin 4) -> gate divider net
# ------------------------------------------------------------------
u1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
u1[1, 2, 3]         += vin        # all source pins -> VIN
u1[5, 6, 7, 8, 9]   += vout       # all drain pins  -> VOUT
u1[4]               += gate       # gate

# ------------------------------------------------------------------
# Gate voltage divider: R1 (VOUT -> gate), R2 (gate -> GND)
# ------------------------------------------------------------------
r1 = Part("test", "R", value="10k", footprint="test:R_0805")
r1[1] += vout
r1[2] += gate

r2 = Part("test", "R", value="100k", footprint="test:R_0805")
r2[1] += gate
r2[2] += gnd

# ------------------------------------------------------------------
# Indicator LED with current-limiting resistor
# ------------------------------------------------------------------
d_led = Part("test", "D", footprint="test:D_SOD123")
r_led = Part("test", "R", value="1k", footprint="test:R_0805")
r_led[1] += vout
r_led[2] += d_led[1]   # resistor -> LED anode
d_led[2] += gnd        # LED cathode -> GND

# ------------------------------------------------------------------
# Decoupling capacitor on the output rail
# ------------------------------------------------------------------
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vout
c1[2] += gnd

ERC()
