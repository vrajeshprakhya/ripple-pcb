from skidl import *

# Nets
vcc   = Net("VCC")
gnd   = Net("GND")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
ho    = Net("HO")
lo    = Net("LO")
vb    = Net("VB")
vs    = Net("VS")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Gate resistors (define BEFORE use)
r_ho = R_0805(value="10k")
r_lo = R_0805(value="10k")

# Decoupling capacitor
c_dec = C_0805(value="100nF")

# Bootstrap capacitor
c_boot = C_0805(value="100nF")

# Gate driver
u1 = Part("test", "UCC27211", footprint="test:UCC27211")
u1[1] += vcc
u1[2] += vb
u1[3] += r_ho[1]
u1[4] += vs
u1[5] += pwm_h
u1[6] += pwm_l
u1[7] += gnd
u1[8] += r_lo[1]

# Gate resistor outputs
r_ho[2] += ho
r_lo[2] += lo

# Decoupling capacitor between VCC and GND
c_dec[1] += vcc
c_dec[2] += gnd

# Bootstrap capacitor between VB (HB) and VS (HS)
c_boot[1] += vb
c_boot[2] += vs

ERC()
