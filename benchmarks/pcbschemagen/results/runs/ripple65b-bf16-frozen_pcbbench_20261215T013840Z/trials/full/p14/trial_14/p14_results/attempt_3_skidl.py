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

# Passive templates (define first)
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_ho = R_0805(value="10k")
r_lo = R_0805(value="10k")

C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")   # decoupling
c_boot = C_0805(value="100nF")  # bootstrap cap HB <-> HS

# Driver IC
u1 = Part("test", "UCC27211", footprint="test:UCC27211")
u1[1] += vcc          # VDD
u1[2] += vb           # HB (bootstrap node output)
u1[3] += r_ho[1]      # HO -> gate resistor
u1[4] += vs           # HS (switch node output)
u1[5] += pwm_h        # HI input
u1[6] += pwm_l        # LI input
u1[7] += gnd          # VSS
u1[8] += r_lo[1]      # LO -> gate resistor

# Gate resistor outputs
r_ho[2] += ho
r_lo[2] += lo

# Decoupling capacitor
c1[1] += vcc
c1[2] += gnd

# Bootstrap capacitor between HB and HS
c_boot[1] += u1[2]
c_boot[2] += u1[4]

ERC()
