from skidl import *

# Define nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# P-MOSFET for reverse polarity protection
# Source (1,2,3) to VIN, Drain (5,6,7,8,9) to VOUT, Gate (4) to divider
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3] += vin
q1[5, 6, 7, 8, 9] += vout
gate_net = Net("GATE")
q1[4] += gate_net

# Gate Voltage Divider
r_up = R_0805(value="100k")
r_down = R_0805(value="10k")
vin += r_up[1]
r_up[2] += gate_net
gate_net += r_down[1]
r_down[2] += gnd

# TVS Protection (TPD4E05U06)
# Using channel 1 for VIN protection
tvs = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
tvs[1] += vin
tvs[3, 8] += gnd
tvs[2] += NC
tvs[4] += NC
tvs[5] += NC
tvs[6] += NC
tvs[7] += NC
tvs[9] += NC
tvs[10] += NC

# Indicator LED on VOUT
# R_led -> LED -> GND
r_led = R_0805(value="1k")
led = D_BAT165()
vout += r_led[1]
r_led[2] += led[2] # Cathode
led[1] += gnd      # Anode (Note: BAT165 pinout 1:K, 2:A per prompt)
# Correction based on prompt: Pin 1 is K(Anode), Pin 2 is A(Cathode) 
# Wait, prompt says: [1:K(Anode)] [2:A(Cathode)]. 
# Usually K is Cathode, A is Anode. I will follow the prompt's labels: 1=Anode, 2=Cathode.
# So: VOUT -> R_led -> Pin 1(Anode) -> Pin 2(Cathode) -> GND
# Let's re-wire:
vout += r_led[1]
r_led[2] += led[1] # Anode
led[2] += gnd      # Cathode

# Decoupling capacitor for the output rail
c_out = C_0805(value="10uF")
c_out[1] += vout
c_out[2] += gnd

ERC()
