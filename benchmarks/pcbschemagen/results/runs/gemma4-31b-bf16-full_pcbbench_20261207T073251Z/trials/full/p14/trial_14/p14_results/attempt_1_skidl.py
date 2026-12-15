from skidl import *

# Define Nets
vcc = Net("VCC")
gnd = Net("GND")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
ho_net = Net("HO")
lo_net = Net("LO")
vb_net = Net("VB")
vs_net = Net("VS")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate Gate Driver
u1 = Part("test", "UCC27211", footprint="test:UCC27211")

# Power and Ground
u1[1] += vcc    # VDD
u1[7] += gnd    # VSS

# Decoupling Capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vcc
c_dec[2] += gnd

# Bootstrap Circuit
# VB is the bootstrap supply node, VS is the source/switch node
u1[2] += vb_net # HB
u1[4] += vs_net # HS

c_boot = C_0805(value="1uF")
c_boot[1] += vb_net
c_boot[2] += vs_net

# Logic Inputs
u1[5] += pwm_h  # HI
u1[6] += pwm_l  # LI

# High-Side Output with Gate Resistor
r_ho = R_0805(value="10")
u1[3] += r_ho[1] # HO pin -> Resistor
r_ho[2] += ho_net # Resistor -> HO output node

# Low-Side Output with Gate Resistor
r_lo = R_0805(value="10")
u1[8] += r_lo[1] # LO pin -> Resistor
r_lo[2] += lo_net # Resistor -> LO output node

ERC()
