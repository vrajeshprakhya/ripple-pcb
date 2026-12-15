from skidl import *

# ----------------------------------------------------------------------
# Nets
# ----------------------------------------------------------------------
pwm   = Net("PWM")     # 3.3 V PWM input
vcc1  = Net("VCC1")    # Primary 3.3 V supply
vcc2  = Net("VCC2")    # Isolated secondary +15 V
vee2  = Net("VEE2")    # Isolated secondary -9 V
gnd1  = Net("GND1")    # Primary logic ground
gnd2  = Net("GND2")    # Isolated secondary ground
out   = Net("OUT")     # Gate drive output (after gate resistor)

# ----------------------------------------------------------------------
# Templates
# ----------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ----------------------------------------------------------------------
# Gate resistor (series between driver OUT and MOSFET gate)
# ----------------------------------------------------------------------
r_gate = R_0805(value="10")
r_gate[2] += out       # Gate drive output node

# ----------------------------------------------------------------------
# Isolated gate driver (UCC5390E)
#   1: VCC1   2: IN+   3: IN-   4: GND1
#   5: VCC2   6: OUT   7: GND2   8: VEE2
# ----------------------------------------------------------------------
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u1[1] += vcc1          # Primary supply 3.3 V
u1[2] += pwm           # PWM input (+)
u1[3] += gnd1          # PWM input (-) -> primary ground
u1[4] += gnd1          # Primary ground
u1[5] += vcc2          # Secondary +15 V
u1[6] += r_gate[1]     # Driver output -> gate resistor
u1[7] += gnd2          # Secondary ground
u1[8] += vee2          # Secondary -9 V

# ----------------------------------------------------------------------
# Isolated bipolar DC/DC (MGJ2D121505SC)
#   1: +VIN   2: -VIN   5: -VOUT   6: 0V   7: +VOUT
# ----------------------------------------------------------------------
u2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u2[1] += vcc1          # Primary +VIN (3.3 V)
u2[2] += gnd1          # Primary -VIN
u2[5] += vee2          # Secondary -VOUT (-9 V)
u2[6] += gnd2          # Secondary 0 V
u2[7] += vcc2          # Secondary +VOUT (+15 V)

# ----------------------------------------------------------------------
# Decoupling capacitors (100 nF on every IC supply pair)
# ----------------------------------------------------------------------
c1 = C_0805(value="100nF")   # UCC5390E primary supply decoupling
c1[1] += vcc1
c1[2] += gnd1

c2 = C_0805(value="100nF")   # UCC5390E secondary +V decoupling
c2[1] += vcc2
c2[2] += gnd2

c3 = C_0805(value="100nF")   # UCC5390E secondary -V decoupling
c3[1] += vee2
c3[2] += gnd2

c4 = C_0805(value="100nF")   # MGJ2D121505SC primary decoupling
c4[1] += vcc1
c4[2] += gnd1

c5 = C_0805(value="100nF")   # MGJ2D121505SC secondary decoupling
c5[1] += vcc2
c5[2] += gnd2

ERC()
