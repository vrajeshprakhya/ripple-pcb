from skidl import *

# ============================================================
# Nets (signal, power rails, and separate ground domains)
# ============================================================
pwm   = Net("PWM")     # 3.3 V logic PWM input
vcc1  = Net("VCC1")    # Primary supply (3.3 V)
vcc2  = Net("VCC2")    # Secondary +15 V rail (isolated)
vee2  = Net("VEE2")    # Secondary -9 V rail (isolated)
gnd1  = Net("GND1")    # Primary ground (isolated from secondary)
gnd2  = Net("GND2")    # Secondary 0 V ground (isolated)
out   = Net("OUT")     # Gate drive output node

# ============================================================
# Passive templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Gate resistor (series with driver OUT, to OUT node)
# Defined before it is referenced by u1[6]
# ============================================================
r_gate = R_0805(value="10")

# ============================================================
# Isolated gate driver: UCC5390E
#   pin1  VCC1  -> primary supply
#   pin2  IN+   -> PWM
#   pin3  IN-   -> GND1
#   pin4  GND1  -> GND1
#   pin5  VCC2  -> secondary +15 V
#   pin6  OUT   -> gate resistor -> OUT node
#   pin7  GND2  -> secondary 0 V
#   pin8  VEE2  -> secondary -9 V
# ============================================================
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u1[1] += vcc1
u1[2] += pwm
u1[3] += gnd1
u1[4] += gnd1
u1[5] += vcc2
u1[6] += r_gate[1]
u1[7] += gnd2
u1[8] += vee2

# ============================================================
# Isolated DC/DC: MGJ2D121505SC
#   pin1  +VIN  -> primary +3.3 V
#   pin2  -VIN  -> primary GND1
#   pin5  -VOUT -> secondary -9 V (VEE2)
#   pin6  0V    -> secondary 0 V (GND2)
#   pin7  +VOUT -> secondary +15 V (VCC2)
#   (pins 3, 4 do not exist on this package - not marked NC)
# ============================================================
u2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u2[1] += vcc1
u2[2] += gnd1
u2[5] += vee2
u2[6] += gnd2
u2[7] += vcc2

# ============================================================
# Close the gate drive path: driver OUT -> gate resistor -> OUT net
# ============================================================
r_gate[2] += out

# ============================================================
# Decoupling capacitors (100 nF per IC supply pair)
# ============================================================
# UCC5390E primary supply pair (VCC1 / GND1)
c1 = C_0805(value="100nF")
c1[1] += vcc1
c1[2] += gnd1

# UCC5390E secondary supply pair (VCC2 / GND2)
c2 = C_0805(value="100nF")
c2[1] += vcc2
c2[2] += gnd2

# MGJ2D121505SC primary supply pair (+VIN / -VIN)
c3 = C_0805(value="100nF")
c3[1] += vcc1
c3[2] += gnd1

# MGJ2D121505SC secondary supply pair (+VOUT / 0V)
c4 = C_0805(value="100nF")
c4[1] += vcc2
c4[2] += gnd2

ERC()
