from skidl import *

# Define nets
vcc   = Net("VCC")
gnd   = Net("GND")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
ho    = Net("HO")
lo    = Net("LO")
vb    = Net("VB")
vs    = Net("VS")

# Instantiate UCC27211 gate driver
u1 = Part("test", "UCC27211", footprint="test:UCC27211")
u1[1] += vcc    # VDD
u1[7] += gnd    # VSS
u1[5] += pwm_h  # HI
u1[6] += pwm_l  # LI
u1[2] += vb     # HB (bootstrap node)
u1[4] += vs     # HS (switch node)

# Gate resistors (1k ohm, 0805)
r_ho = Part("test", "R", value="1k", footprint="test:R_0805")
r_lo = Part("test", "R", value="1k", footprint="test:R_0805")

# High-side output: HO pin -> gate resistor -> HO net
u1[3] += r_ho[1]
r_ho[2] += ho

# Low-side output: LO pin -> gate resistor -> LO net
u1[8] += r_lo[1]
r_lo[2] += lo

# Bootstrap capacitor between VB and VS
c_boot = Part("test", "C", value="1uF", footprint="test:C_0805")
c_boot[1] += vb
c_boot[2] += vs

# Decoupling capacitor for the driver IC
c_dec = Part("test", "C", value="100nF", footprint="test:C_0805")
c_dec[1] += vcc
c_dec[2] += gnd

ERC()
