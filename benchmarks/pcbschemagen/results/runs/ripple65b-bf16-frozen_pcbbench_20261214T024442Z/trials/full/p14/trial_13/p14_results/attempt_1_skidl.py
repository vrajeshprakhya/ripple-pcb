from skidl import *

# Define nets
vcc = Net("VCC")
gnd = Net("GND")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
ho = Net("HO")
lo = Net("LO")
vb = Net("VB")
vs = Net("VS")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate components
u1 = Part("test", "UCC27211", footprint="test:UCC27211")
r_ho = R_0805(value="1k")
r_lo = R_0805(value="1k")
c_boot = C_0805(value="1uF")
c_dec = C_0805(value="100nF")

# Driver connections
u1[1] += vcc      # VDD
u1[2] += vb       # HB
u1[3] += r_ho[1]  # HO through gate resistor
u1[4] += vs       # HS
u1[5] += pwm_h    # HI
u1[6] += pwm_l    # LI
u1[7] += gnd      # VSS
u1[8] += r_lo[1]  # LO through gate resistor

# Gate resistors to output nets
r_ho[2] += ho
r_lo[2] += lo

# Bootstrap capacitor between VB and VS
c_boot[1] += vb
c_boot[2] += vs

# Decoupling capacitor between VCC and GND
c_dec[1] += vcc
c_dec[2] += gnd

ERC()
