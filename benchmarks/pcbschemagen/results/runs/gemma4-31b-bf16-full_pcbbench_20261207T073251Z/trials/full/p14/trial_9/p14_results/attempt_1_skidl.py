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

# IC instantiation
u1 = Part("test", "UCC27211", footprint="test:UCC27211")

# Power and Ground
u1[1] += vcc    # VDD
u1[7] += gnd    # VSS

# Decoupling Capacitor
cvcc = C_0805(value="100nF")
cvcc[1] += vcc
cvcc[2] += gnd

# Inputs
u1[5] += pwm_h   # HI
u1[6] += pwm_l   # LI

# Bootstrap Circuit
# Bootstrap capacitor between HB (pin 2) and HS (pin 4)
cboot = C_0805(value="1uF")
cboot[1] += u1[2] # HB
cboot[2] += u1[4] # HS

# Output Net Mapping
vb_net += u1[2]  # VB is the bootstrap voltage
vs_net += u1[4]  # VS is the switch node (HS)

# Gate Resistors and Outputs
rg_h = R_0805(value="10")
rg_l = R_0805(value="10")

u1[3] += rg_h[1]   # HO pin -> resistor
rg_h[2] += ho_net  # resistor -> HO output net

u1[8] += rg_l[1]   # LO pin -> resistor
rg_l[2] += lo_net  # resistor -> LO output net

ERC()
