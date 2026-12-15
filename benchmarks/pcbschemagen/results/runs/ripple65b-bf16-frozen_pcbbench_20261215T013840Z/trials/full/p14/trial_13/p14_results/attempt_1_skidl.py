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

# Driver
u1 = Part("test", "UCC27211", footprint="test:UCC27211")

# Gate resistors
r_ho = R_0805(value="10")
r_lo = R_0805(value="10")

# Bootstrap capacitor
c_boot = C_0805(value="100nF")

# Decoupling capacitor
c_dec = C_0805(value="100nF")

# Connections
u1[1] += vcc   # VDD
u1[7] += gnd   # VSS
u1[5] += pwm_h # HI
u1[6] += pwm_l # LI
u1[3] += r_ho[1]  # HO -> gate resistor
r_ho[2] += ho
u1[8] += r_lo[1]  # LO -> gate resistor
r_lo[2] += lo
u1[2] += vb    # HB
u1[4] += vs    # HS

c_boot[1] += vb
c_boot[2] += vs

c_dec[1] += vcc
c_dec[2] += gnd

ERC()
