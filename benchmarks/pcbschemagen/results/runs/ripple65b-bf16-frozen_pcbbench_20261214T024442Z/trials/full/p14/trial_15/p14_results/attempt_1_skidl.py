from skidl import *

# Nets
vcc = Net("VCC")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
ho = Net("HO")
lo = Net("LO")
vb = Net("VB")
vs = Net("VS")
gnd = Net("GND")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Gate resistors
r_ho = R_0805(value="1k")
r_lo = R_0805(value="1k")

# Decoupling and bootstrap capacitors
c1 = C_0805(value="100nF")   # decoupling
c2 = C_0805(value="1uF")     # bootstrap

# UCC27211 driver
u1 = Part("test", "UCC27211", footprint="test:UCC27211")
u1[1] += vcc      # VDD
u1[2] += vb       # HB
u1[3] += r_ho[1]  # HO -> gate resistor
u1[4] += vs       # HS
u1[5] += pwm_h    # HI
u1[6] += pwm_l    # LI
u1[7] += gnd      # VSS
u1[8] += r_lo[1]  # LO -> gate resistor

# Connect gate resistors to output nodes
r_ho[2] += ho
r_lo[2] += lo

# Decoupling capacitor
c1[1] += vcc
c1[2] += gnd

# Bootstrap capacitor
c2[1] += vb
c2[2] += vs

ERC()
