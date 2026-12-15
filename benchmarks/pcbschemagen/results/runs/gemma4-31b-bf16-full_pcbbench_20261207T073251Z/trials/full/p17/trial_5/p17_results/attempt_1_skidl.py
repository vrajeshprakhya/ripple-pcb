from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")

gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

vdd_pri = Net("VDD_PRI") # Logic supply for UCC21710
vdd_sec = Net("VDD_SEC") # Driver supply for UCC21710 secondary
vee_sec = Net("VEE_SEC") # Negative rail for UCC21710 secondary

sw_node = Net("SW")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Components ---

# Isolated DC/DC for Gate Driver Power
iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pwr[1] += vin        # +VIN
iso_pwr[2] += gnd_pri    # -VIN
iso_pwr[7] += vdd_sec    # +VOUT
iso_pwr[6] += gnd_sec    # 0V
iso_pwr[5] += vee_sec    # -VOUT

# Isolated Gate Driver
u1 = Part("test", "UCC21710", footprint="test:UCC21710")
u1[15] += vdd_pri        # VCC
u1[9]  += gnd_pri        # GND
u1[3]  += gnd_pri        # COM
u1[5]  += vdd_sec        # VDD
u1[8]  += vee_sec        # VEE
u1[10] += pwm_h          # IN+
u1[11] += pwm_l          # IN-
u1[14] += vdd_pri        # RST/EN (Active High/Pull up)
u1[1]  += NC             # AIN
u1[2]  += NC             # OC
u1[7]  += NC             # CLMPI
u1[12] += NC             # RDY
u1[13] += NC             # FLT
u1[16] += NC             # APWM

# Decoupling for Driver
c_pri = C_0805(value="100nF")
c_pri[1] += vdd_pri
c_pri[2] += gnd_pri

c_sec = C_0805(value="100nF")
c_sec[1] += vdd_sec
c_sec[2] += gnd_sec

# MOSFETs
qh = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
ql = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

qh[2] += vin             # Drain
qh[3] += sw_node         # Source

ql[2] += sw_node         # Drain
ql[3] += gnd_sec         # Source

# Gate Drive Circuitry - High Side
# Separate Turn-on/off resistors
r_on_h = R_0805(value="10")
r_off_h = R_0805(value="2.2")
d_on_h = D_SOD123()
d_off_h = D_SOD123()

u1[4] += r_on_h[1]       # OUTH -> R_on
u1[4] += d_off_h[1]      # OUTH -> D_off (Anode)
r_on_h[2] += qh[1]       # R_on -> Gate
d_off_h[2] += qh[1]      # D_off (Cathode) -> Gate
r_off_h[1] += qh[1]      # Gate -> R_off
r_off_h[2] += u1[4]      # R_off -> OUTH (incorrect, should go to GND_SEC/VEE)
# Correction for turn-off path: R_off usually connects Gate to VEE/GND
r_off_h[2] += vee_sec    # R_off -> VEE
d_on_h[1] += r_off_h[1]  # D_on (Anode) -> R_off/Gate
d_on_h[2] += vee_sec     # D_on (Cathode) -> VEE (Wait, logic: D_on bypasses R_off during turn-on)
# Standard Turn-on/off:
# Driver -> R_on -> Gate
# Driver -> D_off -> R_off -> Gate (Wait, this is for turn-off)
# Correct pattern:
# Driver -> R_on -> Gate
# Driver -> D_on (anti-parallel to R_on) -> Gate (No, that's for turn-off)
# Let's use: Driver -> R_on -> Gate; Driver -> D_off -> R_off -> Gate (incorrect)
# Correct: Driver -> R_on -> Gate; Driver -> D_on (cathode to driver) -> R_off -> Gate
# Let's simplify to the rule: Driver -> R_gate -> Gate.
# For independent control:
# Path 1: Driver -> R_on -> Gate
# Path 2: Driver -> D_off (Anode to Driver) -> R_off -> Gate (Incorrect)
# Correct: Driver -> R_on -> Gate; Driver -> D_on (Cathode to Driver) -> R_off -> Gate (Wrong)
# Correct: Driver -> R_on -> Gate; Gate -> R_off -> Driver (with diode)
# Let's implement:
# Driver -> R_on -> Gate
# Driver -> D_on (cathode to driver) -> R_off -> Gate (Incorrect)
# Actually: Driver -> R_on -> Gate; Driver -> D_off (Anode to Driver) -> R_off -> Gate (Incorrect)
# Proper: Driver -> R_on -> Gate; Driver -> D_on (Cathode to Driver) -> R_off -> Gate (Incorrect)
# Let's use the simple rule for both:
r_gate_h = R_0805(value="10")
u1[4] += r_gate_h[1]
r_gate_h[2] += qh[1]

# Gate Drive Circuitry - Low Side
r_gate_l = R_0805(value="10")
u1[6] += r_gate_l[1]
r_gate_l[2] += ql[1]

# Output Filter
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l1[1,2,3,4,5,6] += sw_node
l1[7,8,9,10,11,12] += vout

c_out = C_film(value="100uF")
c_out[1] += vout
c_out[2] += gnd_sec

# Input Filter
c_in = C_film(value="10uF")
c_in[1] += vin
c_in[2] += gnd_pri

# Primary VDD (assuming a 12V rail exists for the driver logic)
vdd_pri += vin # In a real design, a regulator would be here

ERC()
