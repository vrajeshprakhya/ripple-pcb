from skidl import *

# ---------- Nets ----------
pwm    = Net("PWM")
vcc1   = Net("VCC1")
vcc2   = Net("VCC2")
vee2   = Net("VEE2")
out    = Net("OUT")

gnd_pri = Net("GND_PRI")   # Primary logic ground
gnd_sec = Net("GND_SEC")   # Secondary power ground (isolated)

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- Gate resistor (driver output -> gate node) ----------
r_gate = R_0805(value="10")

# ---------- UCC21710 isolated gate driver ----------
u1 = Part("test", "UCC21710", footprint="test:UCC21710")

# --- Primary side (logic, referenced to GND_PRI) ---
u1[15] += vcc1      # VCC   – primary logic supply (3.3V)
u1[9]  += gnd_pri   # GND   – logic ground
u1[3]  += gnd_pri   # COM   – primary reference 0V
u1[11] += gnd_pri   # IN-   – differential input negative
u1[10] += pwm       # IN+   – differential input positive (PWM)
u1[14] += vcc1      # RST/EN tied high to enable driver

# --- Secondary side (power, referenced to GND_SEC) ---
u1[5] += vcc2       # VDD   – isolated +15V rail
u1[8] += vee2       # VEE   – isolated -9V rail
u1[7] += gnd_sec    # CLMPI – Miller clamp to secondary ground
u1[2] += gnd_sec    # OC    – overcurrent input tied low (disabled)
u1[1] += gnd_sec    # AIN   – analog input tied to secondary ground (sensing disabled)

# --- Gate drive output: OUTH/OUTL -> gate resistor -> OUT ---
u1[4] += r_gate[1]  # OUTH -> gate resistor
u1[6] += r_gate[1]  # OUTL -> gate resistor
r_gate[2] += out    # gate resistor -> OUT (MOSFET gate node)

# --- Unused pins marked NC ---
u1[12] += NC        # RDY  – ready output (unused)
u1[13] += NC        # FLT  – fault output (unused)
u1[16] += NC        # APWM – analog PWM output (unused)

# ---------- Decoupling capacitors (100nF each) ----------
# Primary logic supply decoupling
c1 = C_0805(value="100nF")
c1[1] += vcc1
c1[2] += gnd_pri

# Secondary positive rail decoupling
c2 = C_0805(value="100nF")
c2[1] += vcc2
c2[2] += gnd_sec

# Secondary negative rail decoupling
c3 = C_0805(value="100nF")
c3[1] += vee2
c3[2] += gnd_sec

ERC()
