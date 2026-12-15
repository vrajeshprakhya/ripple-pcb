from skidl import *

# ---- Nets (signal, power rails, ground domains) ----
pwm   = Net("PWM")
vcc1  = Net("VCC1")     # 3.3 V primary supply
vcc2  = Net("VCC2")     # +15 V isolated secondary rail
vee2  = Net("VEE2")     # -9 V isolated secondary rail
out   = Net("OUT")      # Gate drive output (post gate resistor)
gnd1  = Net("GND1")     # Primary logic ground
gnd2  = Net("GND2")     # Isolated secondary ground

# ---- Isolated single-channel gate driver ----
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u1[1] += vcc1           # VCC1 (primary supply)
u1[2] += pwm            # IN+  (PWM input)
u1[3] += gnd1           # IN-  (primary ground reference)
u1[4] += gnd1           # GND1 (primary ground)
u1[5] += vcc2           # VCC2 (+15 V secondary supply)
u1[6] += out            # OUT  (gate drive output)
u1[7] += gnd2           # GND2 (secondary ground)
u1[8] += vee2           # VEE2 (-9 V secondary rail)

# ---- Isolated bipolar DC/DC (+15 / 0 / -9 V) ----
u2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u2[1] += vcc1           # +VIN (primary +)
u2[2] += gnd1           # -VIN (primary -)
u2[5] += vee2           # -VOUT (-9 V secondary)
u2[6] += gnd2           # 0V    (secondary ground reference)
u2[7] += vcc2           # +VOUT (+15 V secondary)

# ---- Passives ----
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Series gate resistor: driver OUT -> gate resistor -> OUT node
r_gate = R_0805(value="10")
u1[6] += r_gate[1]
r_gate[2] += out

# 100 nF decoupling - primary side of UCC5390E
c1 = C_0805(value="100nF")
c1[1] += vcc1
c1[2] += gnd1

# 100 nF decoupling - secondary side of UCC5390E
c2 = C_0805(value="100nF")
c2[1] += vcc2
c2[2] += gnd2

ERC()
