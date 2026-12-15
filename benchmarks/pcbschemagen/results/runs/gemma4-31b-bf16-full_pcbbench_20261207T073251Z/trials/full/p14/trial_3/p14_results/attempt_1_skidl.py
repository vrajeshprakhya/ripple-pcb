from skidl import *

# Define Nets
vcc = Net("VCC")
gnd = Net("GND")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
ho_out = Net("HO")
lo_out = Net("LO")
vb_out = Net("VB")
vs_out = Net("VS")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate Gate Driver
u1 = Part("test", "UCC27211", footprint="test:UCC27211")

# Power Connections
u1[1] += vcc      # VDD
u1[7] += gnd      # VSS

# Decoupling Capacitor (100nF)
cvcc = C_0805(value="100nF")
cvcc[1] += vcc
cvcc[2] += gnd

# Input Connections
u1[5] += pwm_h    # HI
u1[6] += pwm_l    # LI

# Bootstrap Circuit
# VB is the bootstrap voltage node (HB)
# VS is the switch node (HS)
u1[2] += vb_out   # HB -> VB
u1[4] += vs_out   # HS -> VS

# Bootstrap Capacitor (1uF) between VB and VS
cboot = C_0805(value="1uF")
cboot[1] += vb_out
cboot[2] += vs_out

# Gate Resistors and Outputs
rg_h = R_0805(value="10")
rg_l = R_0805(value="10")

u1[3] += rg_h[1]  # HO pin -> Resistor
rg_h[2] += ho_out  # Resistor -> HO net

u1[8] += rg_l[1]  # LO pin -> Resistor
rg_l[2] += lo_out  # Resistor -> LO net

ERC()
