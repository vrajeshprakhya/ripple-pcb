from skidl import *

# Define nets
PWM_H = Net("PWM_H")
PWM_L = Net("PWM_L")
VCC   = Net("VCC")
HO    = Net("HO")
LO    = Net("LO")
VB    = Net("VB")
VS    = Net("VS")
GND   = Net("GND")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Gate resistors (series to MOSFET gates)
r_gate_h = R_0805(value="10k")
r_gate_l = R_0805(value="10k")

# Decoupling capacitor for IC supply
c_dec = C_0805(value="100nF")

# Bootstrap capacitor between HB and HS
c_boot = C_0805(value="100nF")

# UCC27211 gate driver
u1 = Part("test", "UCC27211", footprint="test:UCC27211")

# IC power connections
u1[1] += VCC      # VDD
u1[7] += GND      # VSS

# Logic inputs
u1[5] += PWM_H    # HI
u1[6] += PWM_L    # LI

# Bootstrap and switch node connections
u1[2] += VB       # HB
u1[4] += VS       # HS

# High-side output through gate resistor
u1[3] += r_gate_h[1]
r_gate_h[2] += HO

# Low-side output through gate resistor
u1[8] += r_gate_l[1]
r_gate_l[2] += LO

# Bootstrap capacitor
c_boot[1] += VB
c_boot[2] += VS

# Decoupling capacitor
c_dec[1] += VCC
c_dec[2] += GND

ERC()
