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

# Instantiate UCC27211 gate driver
u1 = Part("test", "UCC27211", footprint="test:UCC27211")
u1[1] += VCC      # VDD
u1[2] += VB       # HB (bootstrap)
u1[3] += r1[1]    # HO through gate resistor
u1[4] += VS       # HS (switch node)
u1[5] += PWM_H    # HI (high-side logic input)
u1[6] += PWM_L    # LI (low-side logic input)
u1[7] += GND      # VSS
u1[8] += r2[1]    # LO through gate resistor

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Gate resistors (10 ohm each)
r1 = R_0805(value="10")
r2 = R_0805(value="10")
r1[2] += HO
r2[2] += LO

# Decoupling capacitor (100nF between VCC and GND)
c_dec = C_0805(value="100nF")
c_dec[1] += VCC
c_dec[2] += GND

# Bootstrap capacitor (100nF between VB and VS)
c_boot = C_0805(value="100nF")
c_boot[1] += VB
c_boot[2] += VS

ERC()
