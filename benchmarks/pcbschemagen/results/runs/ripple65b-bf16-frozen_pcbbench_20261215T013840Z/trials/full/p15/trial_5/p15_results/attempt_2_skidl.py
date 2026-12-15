from skidl import *

# ============================================================
# Nets
# ============================================================
pwm     = Net("PWM")
vcc1    = Net("VCC1")
vcc2    = Net("VCC2")
vee2    = Net("VEE2")
out     = Net("OUT")

gnd_pri = Net("GND_PRI")   # Primary-side ground (3.3 V domain)
gnd_sec = Net("GND_SEC")   # Secondary-side ground (0 V reference, isolated)

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Gate resistor (series between driver OUT and MOSFET gate)
# ============================================================
r_gate = R_0805(value="10")

# ============================================================
# Isolated bipolar DC/DC: +15V / -9V secondary supply
#   Pins: 1=+VIN  2=-VIN  5=-VOUT  6=0V  7=+VOUT
# ============================================================
iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso[1] += vcc1      # Primary +VIN
iso[2] += gnd_pri   # Primary -VIN
iso[5] += vee2      # Secondary -VOUT (-9V)
iso[6] += gnd_sec   # Secondary 0V
iso[7] += vcc2      # Secondary +VOUT (+15V)

# ============================================================
# Isolated gate driver UCC5390E
#   Pins: 1=VCC1 2=IN+ 3=IN- 4=GND1 5=VCC2 6=OUT 7=GND2 8=VEE2
# ============================================================
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u1[1] += vcc1       # Primary supply
u1[2] += pwm        # Differential input +
u1[3] += gnd_pri    # Differential input - (single-ended drive)
u1[4] += gnd_pri    # Primary ground
u1[5] += vcc2       # Secondary +15V supply
u1[6] += r_gate[1]  # Driver output -> gate resistor
u1[7] += gnd_sec    # Secondary ground (0V reference)
u1[8] += vee2       # Secondary negative rail (-9V)

# Gate resistor far end -> OUT node (external MOSFET gate)
r_gate[2] += out

# ============================================================
# 100nF decoupling for every IC (primary and secondary rails)
# ============================================================
# UCC5390E primary-side decoupling
c1 = C_0805(value="100nF")
c1[1] += vcc1
c1[2] += gnd_pri

# UCC5390E secondary-side (+15V) decoupling
c2 = C_0805(value="100nF")
c2[1] += vcc2
c2[2] += gnd_sec

# UCC5390E secondary-side (-9V) decoupling
c3 = C_0805(value="100nF")
c3[1] += vee2
c3[2] += gnd_sec

# Isolated DC/DC primary-side decoupling
c4 = C_0805(value="100nF")
c4[1] += vcc1
c4[2] += gnd_pri

# Isolated DC/DC secondary-side decoupling
c5 = C_0805(value="100nF")
c5[1] += vcc2
c5[2] += gnd_sec

ERC()
