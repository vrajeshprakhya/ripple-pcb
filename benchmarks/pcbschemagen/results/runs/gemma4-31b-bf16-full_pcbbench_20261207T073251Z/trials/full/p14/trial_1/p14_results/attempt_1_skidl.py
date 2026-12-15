from skidl import *

# Define Nets
vcc = Net("VCC")
gnd = Net("GND")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
ho = Net("HO")
lo = Net("LO")
vb = Net("VB")
vs = Net("VS")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate Gate Driver
u1 = Part("test", "UCC27211", footprint="test:UCC27211")

# Power and Ground
u1[1] += vcc      # VDD
u1[7] += gnd      # VSS

# Decoupling Capacitor
cvcc = C_0805(value="100nF")
cvcc[1] += vcc
cvcc[2] += gnd

# Logic Inputs
u1[5] += pwm_h    # HI
u1[6] += pwm_l    # LI

# Bootstrap Circuit
# Cboot between HB and HS
cboot = C_0805(value="1uF")
u1[2] += vb       # HB
u1[2] += cboot[1]
u1[4] += vs       # HS
u1[4] += cboot[2]

# High-Side Output with Gate Resistor
r_ho = R_0805(value="10")
u1[3] += r_ho[1]  # HO pin
r_ho[2] += ho

# Low-Side Output with Gate Resistor
r_lo = R_0805(value="10")
u1[8] += r_lo[1]  # LO pin
r_lo[2] += lo

ERC()
