from skidl import *

# Nets
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
vcc   = Net("VCC")
ho    = Net("HO")
lo    = Net("LO")
vb    = Net("VB")
vs    = Net("VS")
gnd   = Net("GND")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Driver
u1 = Part("test", "UCC27211", footprint="test:UCC27211")

# Gate resistors
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")

# Decoupling capacitor
c1 = C_0805(value="100nF")

# Bootstrap capacitor
c2 = C_0805(value="100nF")

# Connections
u1[1] += vcc
u1[2] += vb
u1[3] += r1[1]
u1[4] += vs
u1[5] += pwm_h
u1[6] += pwm_l
u1[7] += gnd
u1[8] += r2[1]

r1[2] += ho
r2[2] += lo

c1[1] += vcc
c1[2] += gnd

c2[1] += vb
c2[2] += vs

ERC()
