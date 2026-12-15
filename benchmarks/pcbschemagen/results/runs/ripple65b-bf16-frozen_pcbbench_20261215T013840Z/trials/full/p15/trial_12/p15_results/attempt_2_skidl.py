from skidl import *

# ============================================================
# Isolated Gate Driver with Bipolar +15V / -9V Secondary Supply
# ============================================================

# ---------------- Nets ----------------
pwm  = Net("PWM")     # 3.3V PWM input
vcc1 = Net("VCC1")    # Primary supply (3.3V)
vcc2 = Net("VCC2")    # Secondary +15V
vee2 = Net("VEE2")    # Secondary -9V
out  = Net("OUT")     # Gate drive output node

gnd1 = Net("GND1")    # Primary ground domain
gnd2 = Net("GND2")    # Secondary ground (0V reference)

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Passives ----------------
# Gate series resistor (limits dV/dt into MOSFET gate)
r_gate = R_0805(value="10")

# Gate pull-down (ensures MOSFET stays off during startup / driver disable)
r_gpd = R_0805(value="10k")

# ---------------- Decoupling capacitors (100nF on every IC supply pair) ----------------
# UCC5390E primary-side decoupling: VCC1 to GND1
c_u1_pri = C_0805(value="100nF")

# UCC5390E secondary-side decoupling: VCC2 to GND2
c_u1_sec = C_0805(value="100nF")

# MGJ2D121505SC primary-side decoupling: +VIN to -VIN
c_dcdc_pri = C_0805(value="100nF")

# MGJ2D121505SC secondary-side decoupling: +VOUT to 0V
c_dcdc_sec = C_0805(value="100nF")

# ---------------- Isolated DC/DC: MGJ2D121505SC ----------------
# Provides isolated bipolar supply: +15V (VCC2), 0V (GND2), -9V (VEE2)
dc1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")

dc1[1] += vcc1      # +VIN  <- primary +3.3V
dc1[2] += gnd1      # -VIN  <- primary ground
dc1[5] += vee2      # -VOUT -> secondary -9V rail
dc1[6] += gnd2      # 0V    -> secondary ground reference
dc1[7] += vcc2      # +VOUT -> secondary +15V rail

# ---------------- Isolated Gate Driver: UCC5390E ----------------
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")

u1[1] += vcc1       # VCC1  <- primary 3.3V supply
u1[2] += pwm        # IN+   <- 3.3V PWM input
u1[3] += gnd1       # IN-   <- primary ground
u1[4] += gnd1       # GND1  <- primary ground
u1[5] += vcc2       # VCC2  <- secondary +15V
u1[6] += r_gate[1]  # OUT   -> gate series resistor
u1[7] += gnd2       # GND2  <- secondary ground reference
u1[8] += vee2       # VEE2  <- secondary -9V rail

# ---------------- Gate drive output ----------------
# Driver OUT -> gate resistor -> OUT node (MOSFET gate)
u1[6] += r_gate[1]
r_gate[2] += out

# Gate pull-down: keeps the gate at GND2 when driver is off
r_gpd[1] += out
r_gpd[2] += gnd2

# ---------------- Decoupling connections ----------------
# UCC5390E primary-side decoupling
c_u1_pri[1] += vcc1
c_u1_pri[2] += gnd1

# UCC5390E secondary-side decoupling
c_u1_sec[1] += vcc2
c_u1_sec[2] += gnd2

# MGJ2D121505SC primary-side decoupling
c_dcdc_pri[1] += vcc1
c_dcdc_pri[2] += gnd1

# MGJ2D121505SC secondary-side decoupling
c_dcdc_sec[1] += vcc2
c_dcdc_sec[2] += gnd2

ERC()
