from skidl import *

# Nets
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
vcc   = Net("VCC")
gnd   = Net("GND")
ho    = Net("HO")
lo    = Net("LO")
vb    = Net("VB")
vs    = Net("VS")

# Driver
u1 = Part("test", "UCC27211", footprint="test:UCC27211")

# Gate resistors
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="1k")
r2 = R_0805(value="1k")

# Capacitors
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c_dec  = C_0805(value="100nF")
c_boot = C_0805(value="1uF")

# Connections
u1[1] += vcc   # VDD
u1[2] += vb    # HB
u1[3] += r1[1] # HO -> gate resistor
r1[2] += ho
u1[4] += vs    # HS
u1[5] += pwm_h # HI
u1[6] += pwm_l # LI
u1[7] += gnd   # VSS
u1[8] += r2[1] # LO -> gate resistor
r2[2] += lo

c_dec[1] += vcc
c_dec[2] += gnd

c_boot[1] += vb
c_boot[2] += vs

ERC()
