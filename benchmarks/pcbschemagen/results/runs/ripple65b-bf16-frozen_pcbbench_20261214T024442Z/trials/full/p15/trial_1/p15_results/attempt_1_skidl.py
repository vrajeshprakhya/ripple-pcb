from skidl import *

# ============================================================
# Isolated Gate Driver with Bipolar (+15V / -9V) Secondary Supply
# ============================================================

# ---------------- Nets ----------------
pwm  = Net("PWM")     # 3.3V PWM input
vcc1 = Net("VCC1")    # Primary supply
vcc2 = Net("VCC2")    # Secondary +15V rail
vee2 = Net("VEE2")    # Secondary -9V rail
out  = Net("OUT")     # Gate drive output
gnd1 = Net("GND1")    # Primary ground (logic side)
gnd2 = Net("GND2")    # Secondary 0V reference

# ---------------- Gate resistor ----------------
# Series gate resistor between driver OUT and gate node
r_gate = Part("test", "R", value="100", footprint="test:R_0805")
r_gate[2] += out

# ---------------- Isolated gate driver (UCC5390E) ----------------
# Pin 1: VCC1  (primary supply)
# Pin 2: IN+   (PWM input)
# Pin 3: IN-   (single-ended ref -> GND1)
# Pin 4: GND1  (primary ground)
# Pin 5: VCC2  (secondary +15V)
# Pin 6: OUT   (gate drive output)
# Pin 7: GND2  (secondary 0V)
# Pin 8: VEE2  (secondary -9V)
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u1[1] += vcc1
u1[2] += pwm
u1[3] += gnd1
u1[4] += gnd1
u1[5] += vcc2
u1[6] += r_gate[1]
u1[7] += gnd2
u1[8] += vee2

# ---------------- Isolated DC/DC (MGJ2D121505SC) ----------------
# Pin 1: +VIN   (primary +Vin)
# Pin 2: -VIN   (primary -Vin / GND1)
# Pin 5: -VOUT  (secondary -9V)
# Pin 6: 0V     (secondary 0V / GND2)
# Pin 7: +VOUT  (secondary +15V)
iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso[1] += vcc1
iso[2] += gnd1
iso[5] += vee2
iso[6] += gnd2
iso[7] += vcc2

# ---------------- Decoupling capacitors ----------------
# Primary side: VCC1 <-> GND1
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vcc1
c1[2] += gnd1

# Secondary +15V: VCC2 <-> GND2
c2 = Part("test", "C", value="100nF", footprint="test:C_0805")
c2[1] += vcc2
c2[2] += gnd2

# Secondary -9V: VEE2 <-> GND2
c3 = Part("test", "C", value="100nF", footprint="test:C_0805")
c3[1] += vee2
c3[2] += gnd2

ERC()
