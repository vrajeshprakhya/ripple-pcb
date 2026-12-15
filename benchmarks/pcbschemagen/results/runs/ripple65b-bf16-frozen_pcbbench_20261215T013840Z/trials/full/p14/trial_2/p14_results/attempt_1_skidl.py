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

# Power and logic inputs
u1[1] += VCC       # VDD
u1[7] += GND       # VSS
u1[5] += PWM_H     # HI
u1[6] += PWM_L     # LI

# Gate resistors and outputs
r_ho = R_0805(value="1k")
r_lo = R_0805(value="1k")
u1[3] += r_ho[1]   # HO pin -> gate resistor
r_ho[2] += HO      # -> HO net
u1[8] += r_lo[1]   # LO pin -> gate resistor
r_lo[2] += LO      # -> LO net

# Bootstrap and switch node outputs
u1[2] += VB        # HB pin -> VB net
u1[4] += VS        # HS pin -> VS net

# Bootstrap capacitor between VB and VS
c_boot = C_0805(value="1uF")
c_boot[1] += VB
c_boot[2] += VS

# Decoupling capacitor between VCC and GND
c_dec = C_0805(value="100nF")
c_dec[1] += VCC
c_dec[2] += GND

ERC()
