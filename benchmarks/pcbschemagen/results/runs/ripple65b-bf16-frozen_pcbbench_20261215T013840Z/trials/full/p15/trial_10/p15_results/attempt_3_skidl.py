from skidl import *

# ============================================================
# Isolated Gate Driver with Bipolar +/-15/-9V Secondary Supply
# ============================================================

# ---------------- Nets ----------------
pwm  = Net("PWM")     # 3.3V PWM logic input
vcc1 = Net("VCC1")    # Primary supply (3.3V)
vcc2 = Net("VCC2")    # Secondary +VOUT (+15V)
vee2 = Net("VEE2")    # Secondary -VOUT (-9V)
out  = Net("OUT")     # Gate driver output (after gate resistor)
gnd1 = Net("GND1")    # Primary ground  (isolated from GND2)
gnd2 = Net("GND2")    # Secondary ground (isolated from GND1)

# ---------------- Gate Resistor (defined BEFORE use) ----------------
rg = Part("test", "R", value="10", footprint="test:R_0805")
rg[2] += out          # gate resistor -> OUT node (gate of MOSFET in real design)

# ---------------- Isolated Gate Driver (UCC5390E) ----------------
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u1[1] += vcc1         # VCC1 - primary supply (3.3V)
u1[2] += pwm          # IN+  - PWM input
u1[3] += gnd1         # IN-  - primary ground reference
u1[4] += gnd1         # GND1 - primary ground
u1[5] += vcc2         # VCC2 - secondary positive rail (+15V)
u1[6] += rg[1]        # OUT  - gate drive output -> gate resistor
u1[7] += gnd2         # GND2 - secondary ground (0V)
u1[8] += vee2         # VEE2 - secondary negative rail (-9V)

# ---------------- Isolated Bipolar DC/DC (MGJ2D121505SC) ----------------
u2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u2[1] += vcc1         # +VIN - primary positive input (3.3V)
u2[2] += gnd1         # -VIN - primary negative input
u2[5] += vee2         # -VOUT - secondary negative output (-9V)
u2[6] += gnd2         # 0V    - secondary ground reference
u2[7] += vcc2         # +VOUT - secondary positive output (+15V)

# ---------------- Decoupling Capacitors (100nF per IC supply pair) ----------------
# UCC5390E primary-side decoupling (VCC1 <-> GND1)
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vcc1
c1[2] += gnd1

# UCC5390E secondary-side decoupling (VCC2 <-> GND2)
c2 = Part("test", "C", value="100nF", footprint="test:C_0805")
c2[1] += vcc2
c2[2] += gnd2

# MGJ2D121505SC primary-side decoupling (+VIN <-> -VIN)
c3 = Part("test", "C", value="100nF", footprint="test:C_0805")
c3[1] += vcc1
c3[2] += gnd1

# MGJ2D121505SC secondary-side decoupling (+VOUT <-> 0V)
c4 = Part("test", "C", value="100nF", footprint="test:C_0805")
c4[1] += vcc2
c4[2] += gnd2

ERC()
