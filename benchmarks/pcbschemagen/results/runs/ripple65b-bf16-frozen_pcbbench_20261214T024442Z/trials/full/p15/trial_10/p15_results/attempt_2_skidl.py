from skidl import *

# ============================================================
# Isolated Gate Driver with Bipolar +/-15V/-9V Secondary Supply
# ============================================================

# ---------------- Nets ----------------
pwm  = Net("PWM")     # 3.3V PWM input
vcc1 = Net("VCC1")    # Primary supply (3.3V logic domain)
vcc2 = Net("VCC2")    # Secondary +15V rail (isolated)
vee2 = Net("VEE2")    # Secondary -9V rail (isolated)
out  = Net("OUT")     # Gate drive output
gnd1 = Net("GND1")    # Primary ground
gnd2 = Net("GND2")    # Secondary ground (0V reference)

# ---------------- Gate resistor (series to OUT) ----------------
r_gate = Part("test", "R", value="10", footprint="test:R_0805")

# ---------------- Isolated gate driver: UCC5390E ----------------
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u1[1] += vcc1        # VCC1  - primary supply
u1[2] += pwm         # IN+   - PWM input
u1[3] += gnd1        # IN-   - primary ground reference
u1[4] += gnd1        # GND1  - primary ground
u1[5] += vcc2        # VCC2  - secondary +15V
u1[6] += r_gate[1]   # OUT   - gate drive output through gate resistor
u1[7] += gnd2        # GND2  - secondary ground (0V)
u1[8] += vee2        # VEE2  - secondary -9V

# ---------------- Isolated bipolar DC/DC: MGJ2D121505SC ----------------
iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso[1] += vcc1       # +VIN  - primary +input
iso[2] += gnd1       # -VIN  - primary -input
iso[5] += vee2       # -VOUT - secondary -9V output
iso[6] += gnd2       # 0V    - secondary 0V reference
iso[7] += vcc2       # +VOUT - secondary +15V output

# ---------------- Gate resistor to OUT node ----------------
r_gate[2] += out

# ---------------- Decoupling capacitors (100nF per IC supply) ----------------
# Primary side decoupling (UCC5390E VCC1/GND1 and MGJ2D +VIN/-VIN)
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vcc1
c1[2] += gnd1

# Secondary +15V decoupling (UCC5390E VCC2/GND2)
c2 = Part("test", "C", value="100nF", footprint="test:C_0805")
c2[1] += vcc2
c2[2] += gnd2

# Secondary -9V decoupling (UCC5390E VEE2/GND2)
c3 = Part("test", "C", value="100nF", footprint="test:C_0805")
c3[1] += vee2
c3[2] += gnd2

ERC()
