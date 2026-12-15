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

# Gate resistors
r_ho = R_0805(value="10k")
r_lo = R_0805(value="10k")

# Decoupling and bootstrap capacitors
c1 = C_0805(value="100nF")   # VCC to GND decoupling
c2 = C_0805(value="100nF")   # VB to VS bootstrap

# UCC27211 gate driver
u1 = Part("test", "UCC27211", footprint="test:UCC27211")

# Power connections
u1[1] += VCC
u1[7] += GND

# Logic inputs
u1[5] += PWM_H
u1[6] += PWM_L

# High-side output with gate resistor
u1[3] += r_ho[1]
r_ho[2] += HO

# Low-side output with gate resistor
u1[8] += r_lo[1]
r_lo[2] += LO

# Bootstrap connections
u1[2] += VB
u1[4] += VS

# Decoupling capacitor
c1[1] += VCC
c1[2] += GND

# Bootstrap capacitor
c2[1] += VB
c2[2] += VS

ERC()
