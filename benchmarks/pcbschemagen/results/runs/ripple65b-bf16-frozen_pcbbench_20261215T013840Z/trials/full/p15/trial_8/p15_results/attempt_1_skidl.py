from skidl import *

# Nets
pwm = Net("PWM")
vcc1 = Net("VCC1")
vcc2 = Net("VCC2")
vee2 = Net("VEE2")
out = Net("OUT")
gnd1 = Net("GND1")
gnd2 = Net("GND2")

# Gate resistor (10 ohm)
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_gate = R_0805(value="10")

# Isolated gate driver UCC5390E
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u1[1] += vcc1        # VCC1 (primary supply)
u1[2] += pwm         # IN+ (PWM input)
u1[3] += gnd1        # IN- (primary ground)
u1[4] += gnd1        # GND1 (primary ground)
u1[5] += vcc2        # VCC2 (secondary +15V)
u1[6] += r_gate[1]   # OUT -> gate resistor
u1[7] += gnd2        # GND2 (secondary ground)
u1[8] += vee2        # VEE2 (secondary -9V)

# Gate resistor to output node
r_gate[2] += out

# Decoupling capacitors (100nF)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

c1 = C_0805(value="100nF")
c1[1] += vcc1
c1[2] += gnd1

c2 = C_0805(value="100nF")
c2[1] += vcc2
c2[2] += gnd2

c3 = C_0805(value="100nF")
c3[1] += vee2
c3[2] += gnd2

ERC()
