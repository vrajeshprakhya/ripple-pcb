from skidl import *

# Define nets (signals, power rails, ground)
vcc   = Net("VCC")
gnd   = Net("GND")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
ho    = Net("HO")
lo    = Net("LO")
vb    = Net("VB")
vs    = Net("VS")

# Instantiate gate resistors (10k standard value) BEFORE use
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")

# Instantiate decoupling and bootstrap capacitors
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c2 = C_0805(value="1uF")

# Instantiate IC (UCC27211 bootstrap half-bridge gate driver)
u1 = Part("test", "UCC27211", footprint="test:UCC27211")
u1[1] += vcc        # VDD
u1[2] += vb         # HB (bootstrap)
u1[3] += r1[1]      # HO -> gate resistor r1
u1[4] += vs         # HS (switch node)
u1[5] += pwm_h      # HI
u1[6] += pwm_l      # LI
u1[7] += gnd        # VSS
u1[8] += r2[1]      # LO -> gate resistor r2

# Gate resistor connections to output nodes
r1[2] += ho
r2[2] += lo

# Decoupling capacitor (100nF between VDD and GND)
c1[1] += vcc
c1[2] += gnd

# Bootstrap capacitor (1uF between VB and VS)
c2[1] += vb
c2[2] += vs

ERC()
