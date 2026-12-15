from skidl import *

# Define nets
PWM_H = Net("PWM_H")
PWM_L = Net("PWM_L")
VCC = Net("VCC")
GND = Net("GND")
HO = Net("HO")
LO = Net("LO")
VB = Net("VB")
VS = Net("VS")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Gate resistors
r_ho = R_0805(value="10k")
r_lo = R_0805(value="10k")

# Bootstrap capacitor
c_boot = C_0805(value="100nF")

# Decoupling capacitor
c_dec = C_0805(value="100nF")

# UCC27211 gate driver
u1 = Part("test", "UCC27211", footprint="test:UCC27211")
u1[1] += VCC      # VDD
u1[2] += VB       # HB
u1[3] += r_ho[1]  # HO driver output -> gate resistor
u1[4] += VS       # HS
u1[5] += PWM_H    # HI
u1[6] += PWM_L    # LI
u1[7] += GND      # VSS
u1[8] += r_lo[1]  # LO driver output -> gate resistor

# Connect gate resistors to output nets
r_ho[2] += HO
r_lo[2] += LO

# Bootstrap capacitor between HB and HS
c_boot[1] += VB
c_boot[2] += VS

# Decoupling capacitor between VCC and GND
c_dec[1] += VCC
c_dec[2] += GND

ERC()
