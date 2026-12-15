from skidl import *

# Define nets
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

# Instantiate IC
u1 = Part("test", "UCC27211", footprint="test:UCC27211")

# Power and Ground
u1[1] += vcc       # VDD
u1[7] += gnd       # VSS

# Decoupling capacitor for VCC
cvcc = C_0805(value="100nF")
cvcc[1] += vcc
cvcc[2] += gnd

# Inputs
u1[5] += pwm_h     # HI
u1[6] += pwm_l     # LI

# Bootstrap Circuit
# VB is the HB pin, VS is the HS pin
u1[2] += vb_net    # HB
u1[4] += vs_net    # HS

# Bootstrap Capacitor between VB and VS
cboot = C_0805(value="1uF")
cboot[1] += vb_net
cboot[2] += vs_net

# High-side output with gate resistor
rg_h = R_0805(value="10")
u1[3] += rg_h[1]   # HO pin -> Resistor
rg_h[2] += ho_net  # Resistor -> HO net

# Low-side output with gate resistor
rg_l = R_0805(value="10")
u1[8] += rg_l[1]   # LO pin -> Resistor
rg_l[2] += lo_net  # Resistor -> LO net

ERC()
