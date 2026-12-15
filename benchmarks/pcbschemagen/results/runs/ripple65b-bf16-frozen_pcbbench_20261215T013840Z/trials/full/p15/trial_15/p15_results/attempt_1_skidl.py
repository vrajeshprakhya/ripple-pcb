from skidl import *

# ============================================================
# Isolated Gate Driver: PWM (3.3V) -> OUT (+15V/-9V gate drive)
# ============================================================

# ---------------- Nets ----------------
pwm   = Net("PWM")     # Input PWM signal (3.3V logic)
vcc1  = Net("VCC1")    # Primary supply (3.3V)
vcc2  = Net("VCC2")    # Secondary positive rail (+15V)
vee2  = Net("VEE2")    # Secondary negative rail (-9V)
out   = Net("OUT")     # Gate drive output (after gate resistor)
gnd1  = Net("GND1")    # Primary ground domain
gnd2  = Net("GND2")    # Secondary ground domain (isolated from GND1)

# ---------------- Gate resistor (series to gate) ----------------
r_gate = Part("test", "R", value="10", footprint="test:R_0805")
r_gate[1] += Net("DRV_OUT")   # Driver OUT side
r_gate[2] += out              # Gate node side

# ---------------- Isolated gate driver: UCC5390E ----------------
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u1[1] += vcc1                 # VCC1  - primary supply (3.3V)
u1[2] += pwm                  # IN+   - PWM input
u1[3] += gnd1                 # IN-   - primary ground reference
u1[4] += gnd1                 # GND1  - primary ground
u1[5] += vcc2                 # VCC2  - secondary +15V
u1[6] += r_gate[1]            # OUT   - gate drive through series resistor
u1[7] += gnd2                 # GND2  - secondary ground (0V)
u1[8] += vee2                 # VEE2  - secondary -9V rail

# ---------------- Isolated bipolar DC/DC: MGJ2D121505SC ----------------
# Provides +15V / 0V / -9V on the secondary side from 3.3V primary input.
u2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u2[1] += vcc1                 # +VIN  - primary +3.3V
u2[2] += gnd1                 # -VIN  - primary ground
u2[5] += vee2                 # -VOUT - secondary -9V
u2[6] += gnd2                 # 0V    - secondary ground
u2[7] += vcc2                 # +VOUT - secondary +15V

# ---------------- Decoupling capacitors (100nF each) ----------------
# UCC5390E primary side: VCC1 to GND1
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vcc1
c1[2] += gnd1

# UCC5390E secondary side: VCC2 (+15V) to GND2
c2 = Part("test", "C", value="100nF", footprint="test:C_0805")
c2[1] += vcc2
c2[2] += gnd2

# UCC5390E negative rail: VEE2 (-9V) to GND2
c3 = Part("test", "C", value="100nF", footprint="test:C_0805")
c3[1] += vee2
c3[2] += gnd2

# Isolated DC/DC primary side: +VIN to -VIN
c4 = Part("test", "C", value="100nF", footprint="test:C_0805")
c4[1] += vcc1
c4[2] += gnd1

# Isolated DC/DC secondary side: +VOUT (+15V) to 0V
c5 = Part("test", "C", value="100nF", footprint="test:C_0805")
c5[1] += vcc2
c5[2] += gnd2

ERC()
