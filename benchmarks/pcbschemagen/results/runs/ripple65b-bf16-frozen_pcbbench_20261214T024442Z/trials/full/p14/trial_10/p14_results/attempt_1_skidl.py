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

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate UCC27211 gate driver
u1 = Part("test", "UCC27211", footprint="test:UCC27211")

# Gate resistors (10k)
r_ho = R_0805(value="10k")
r_lo = R_0805(value="10k")

# Decoupling capacitor (100nF)
c1 = C_0805(value="100nF")

# Bootstrap capacitor (100nF)
c2 = C_0805(value="100nF")

# Connections
u1[1] += VCC          # VDD to VCC
u1[2] += VB           # HB to VB
u1[3] += r_ho[1]      # HO through gate resistor
r_ho[2] += HO         # HO output node
u1[4] += VS           # HS to VS
u1[5] += PWM_H        # HI to PWM_H
u1[6] += PWM_L        # LI to PWM_L
u1[7] += GND          # VSS to GND
u1[8] += r_lo[1]      # LO through gate resistor
r_lo[2] += LO         # LO output node

# Decoupling capacitor between VCC and GND
c1[1] += VCC
c1[2] += GND

# Bootstrap capacitor between VB and VS
c2[1] += VB
c2[2] += VS

ERC()
