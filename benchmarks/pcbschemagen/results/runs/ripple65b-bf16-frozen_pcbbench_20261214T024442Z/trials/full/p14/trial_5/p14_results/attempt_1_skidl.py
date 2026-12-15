from skidl import *

# Define nets
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
vcc   = Net("VCC")
ho    = Net("HO")
lo    = Net("LO")
vb    = Net("VB")
vs    = Net("VS")
gnd   = Net("GND")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Gate resistors
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")

# Bootstrap capacitor
c1 = C_0805(value="1uF")

# Decoupling capacitor
c2 = C_0805(value="100nF")

# UCC27211 gate driver
u1 = Part("test", "UCC27211", footprint="test:UCC27211")

# Power connections
u1[1] += vcc          # VDD
u1[7] += gnd          # VSS

# Logic inputs
u1[5] += pwm_h        # HI
u1[6] += pwm_l        # LI

# High-side output through gate resistor
u1[3] += r1[1]        # HO -> R1
r1[2] += ho           # R1 -> HO output

# Low-side output through gate resistor
u1[8] += r2[1]        # LO -> R2
r2[2] += lo           # R2 -> LO output

# Bootstrap network
u1[2] += vb           # HB -> VB output
u1[4] += vs           # HS -> VS output
c1[1] += vb           # Bootstrap cap between VB and VS
c1[2] += vs

# Decoupling capacitor
c2[1] += vcc
c2[2] += gnd

ERC()
