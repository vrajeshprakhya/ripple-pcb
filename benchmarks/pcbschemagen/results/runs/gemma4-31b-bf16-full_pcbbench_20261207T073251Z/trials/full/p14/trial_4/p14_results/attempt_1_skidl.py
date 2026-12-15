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

# IC Instance
u1 = Part("test", "UCC27211", footprint="test:UCC27211")

# Power and Ground
u1[1] += vcc    # VDD
u1[7] += gnd    # VSS

# Decoupling Capacitor (100nF)
cvcc = C_0805(value="100nF")
cvcc[1] += vcc
cvcc[2] += gnd

# Inputs
u1[5] += pwm_h  # HI
u1[6] += pwm_l  # LI

# Bootstrap Circuit
# VB is the bootstrap pin (HB), VS is the switch node (HS)
u1[2] += vb_net  # HB
u1[4] += vs_net  # HS

# Bootstrap Capacitor (1uF) between HB and HS
cboot = C_0805(value="1uF")
cboot[1] += vb_net
cboot[2] += vs_net

# High Side Output with Gate Resistor
rg_h = R_0805(value="10")
u1[3] += rg_h[1]   # HO pin
rg_h[2] += ho_net  # To HO net

# Low Side Output with Gate Resistor
rg_l = R_0805(value="10")
u1[8] += rg_l[1]   # LO pin
rg_l[2] += lo_net  # To LO net

ERC()
