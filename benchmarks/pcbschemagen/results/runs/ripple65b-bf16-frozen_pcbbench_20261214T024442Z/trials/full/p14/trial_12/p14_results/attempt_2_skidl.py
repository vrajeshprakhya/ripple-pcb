from skidl import *

# Input nets
PWM_H = Net("PWM_H")
PWM_L = Net("PWM_L")
VCC   = Net("VCC")

# Output nets
HO = Net("HO")
LO = Net("LO")
VB = Net("VB")
VS = Net("VS")

# Ground net
GND = Net("GND")

# Instantiate components
u1 = Part("test", "UCC27211", footprint="test:UCC27211")
r_ho = Part("test", "R", value="1k", footprint="test:R_0805")
r_lo = Part("test", "R", value="1k", footprint="test:R_0805")
c_boot = Part("test", "C", value="100nF", footprint="test:C_0805")
c_vdd = Part("test", "C", value="100nF", footprint="test:C_0805")

# Driver connections
u1[1] += VCC      # VDD
u1[2] += VB       # HB (bootstrap voltage node)
u1[3] += r_ho[1]  # HO -> gate resistor
u1[4] += VS       # HS (switch node)
u1[5] += PWM_H    # HI (high-side logic input)
u1[6] += PWM_L    # LI (low-side logic input)
u1[7] += GND      # VSS
u1[8] += r_lo[1]  # LO -> gate resistor

# Gate resistor outputs
r_ho[2] += HO
r_lo[2] += LO

# Bootstrap capacitor between VB and VS
c_boot[1] += VB
c_boot[2] += VS

# Decoupling capacitor between VCC and GND
c_vdd[1] += VCC
c_vdd[2] += GND

ERC()
