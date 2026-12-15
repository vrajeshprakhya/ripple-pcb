from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vin    = Net("VIN")
vout   = Net("VOUT")
gnd    = Net("GND")
gate   = Net("GATE")
led_a  = Net("LED_ANODE")

# ------------------------------------------------------------------
# TVS / transient clamp on input (anode->GND, cathode->VIN)
# ------------------------------------------------------------------
tvs = Part("test", "D", footprint="test:D_SOD123")
tvs[1] += gnd      # Anode
tvs[2] += vin      # Cathode

# ------------------------------------------------------------------
# P-MOSFET reverse polarity protection pass element
#   Source (1,2,3) -> VOUT ; Drain (5,6,7,8,9) -> VIN ; Gate (4) -> divider
# ------------------------------------------------------------------
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3] += vout
q1[4]       += gate
q1[5, 6, 7, 8, 9] += vin

# ------------------------------------------------------------------
# Gate voltage divider: VOUT -- R1 -- gate -- R2 -- GND
# ------------------------------------------------------------------
r1 = Part("test", "R", value="10k", footprint="test:R_0805")
r2 = Part("test", "R", value="10k", footprint="test:R_0805")
vout += r1[1]
r1[2] += gate
gate += r2[1]
r2[2] += gnd

# ------------------------------------------------------------------
# Indicator LED: VOUT -> LED -> 1k -> GND
# ------------------------------------------------------------------
led  = Part("test", "D", footprint="test:D_SOD123")
rled = Part("test", "R", value="1k", footprint="test:R_0805")
vout += led[2]            # Cathode to VOUT
led[1] += led_a           # Anode
led_a += rled[1]
rled[2] += gnd

# ------------------------------------------------------------------
# Decoupling capacitors
# ------------------------------------------------------------------
c_vin = Part("test", "C", value="100nF", footprint="test:C_0805")
c_vin[1] += vin
c_vin[2] += gnd

c_vout = Part("test", "C", value="100nF", footprint="test:C_0805")
c_vout[1] += vout
c_vout[2] += gnd

ERC()
