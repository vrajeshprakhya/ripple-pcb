from skidl import *

# Define nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
gate_net = Net("GATE")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123") # Using for LED

# P-MOSFET for Reverse Polarity Protection
# Source: 1,2,3 | Gate: 4 | Drain: 5,6,7,8,9
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3] += vin
q1[4] += gate_net
q1[5, 6, 7, 8, 9] += vout

# Gate Voltage Divider
# R_top from VIN to Gate, R_bottom from Gate to GND
r_top = R_0805(value="100k")
r_bottom = R_0805(value="10k")

vin += r_top[1]
r_top[2] += gate_net
gate_net += r_bottom[1]
r_bottom[2] += gnd

# TVS Protection (TPD4E05U06)
# Pin 1: D1+ (to VIN), Pin 3,8: GND
tvs1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
tvs1[1] += vin
tvs1[3, 8] += gnd
tvs1[2, 4, 5, 6, 7, 9, 10] += NC

# Indicator LED on VOUT
# VOUT -> R_led -> LED -> GND
r_led = R_0805(value="1k")
led1 = D_SOD123(value="Green")

vout += r_led[1]
r_led[2] += led1[2] # Cathode/Anode depends on part, usually 2 is cathode for D_SOD123 in some libs, 
                    # but based on provided D component: 1:K(Anode), 2:A(Cathode)
                    # Correcting to provided D pins: 1:K(Anode), 2:A(Cathode) -> Wait, usually K=Cathode, A=Anode.
                    # The prompt says [1:K(Anode)] [2:A(Cathode)], which is inverted from standard.
                    # I will follow the prompt's explicit pin labels: 1=Anode, 2=Cathode.
led1[1] += r_led[2] 
led1[2] += gnd

# Decoupling capacitor on VOUT for stability
c_out = C_0805(value="10uF")
c_out[1] += vout
c_out[2] += gnd

ERC()
