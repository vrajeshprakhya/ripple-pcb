from skidl import *

# Nets
PWM_H = Net("PWM_H")
PWM_L = Net("PWM_L")
VCC   = Net("VCC")
HO    = Net("HO")
LO    = Net("LO")
VB    = Net("VB")
VS    = Net("VS")
GND   = Net("GND")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Gate resistors (series with driver outputs)
r_ho = R_0805(value="10k")
r_lo = R_0805(value="10k")

# Decoupling capacitor for VDD
c1 = C_0805(value="100nF")

# Bootstrap capacitor between HB and HS
c2 = C_0805(value="1uF")

# Gate driver IC
u1 = Part("test", "UCC27211", footprint="test:UCC27211")

# Connections
u1[1] += VCC      # VDD
u1[2] += VB       # HB
u1[3] += r_ho[1]  # HO -> gate resistor
u1[4] += VS       # HS
u1[5] += PWM_H    # HI
u1[6] += PWM_L    # LI
u1[7] += GND      # VSS
u1[8] += r_lo[1]  # LO -> gate resistor

r_ho[2] += HO
r_lo[2] += LO

c1[1] += VCC
c1[2] += GND

c2[1] += VB
c2[2] += VS

ERC()
