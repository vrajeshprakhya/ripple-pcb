from skidl import *

# ==================== Nets ====================
pwm  = Net("PWM")
vcc1 = Net("VCC1")
gnd1 = Net("GND1")
vcc2 = Net("VCC2")
vee2 = Net("VEE2")
gnd2 = Net("GND2")
out  = Net("OUT")

# ==================== Passives ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Gate resistor (driver OUT -> gate node)
r_gate = R_0805(value="10R")

# Decoupling capacitors
c1 = C_0805(value="100nF")   # UCC5390E primary: VCC1-GND1
c2 = C_0805(value="100nF")   # UCC5390E secondary: VCC2-GND2
c3 = C_0805(value="100nF")   # MGJ2D121505SC primary: +VIN/-VIN
c4 = C_0805(value="100nF")   # MGJ2D121505SC secondary: +VOUT/0V
c5 = C_0805(value="100nF")   # VEE2-GND2 decoupling

# ==================== ICs ====================
# Isolated single-channel gate driver
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u1[1] += vcc1        # VCC1  (primary supply)
u1[2] += pwm         # IN+   (PWM input)
u1[3] += gnd1        # IN-   (primary ground reference)
u1[4] += gnd1        # GND1  (primary ground)
u1[5] += vcc2        # VCC2  (secondary +15V)
u1[6] += r_gate[1]   # OUT   -> gate resistor
u1[7] += gnd2        # GND2  (isolated ground)
u1[8] += vee2        # VEE2  (secondary -9V)

# Isolated bipolar DC/DC (+15V / 0V / -9V)
u2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u2[1] += vcc1        # +VIN  (primary +)
u2[2] += gnd1        # -VIN  (primary -)
u2[5] += vee2        # -VOUT (secondary -9V)
u2[6] += gnd2        # 0V    (secondary isolated ground)
u2[7] += vcc2        # +VOUT (secondary +15V)

# ==================== Connections ====================
# Gate resistor -> output node
r_gate[2] += out

# Decoupling
c1[1] += vcc1
c1[2] += gnd1

c2[1] += vcc2
c2[2] += gnd2

c3[1] += vcc1
c3[2] += gnd1

c4[1] += vcc2
c4[2] += gnd2

c5[1] += vee2
c5[2] += gnd2

ERC()
