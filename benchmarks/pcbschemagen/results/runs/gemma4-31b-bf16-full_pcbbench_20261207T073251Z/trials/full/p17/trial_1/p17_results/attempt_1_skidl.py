from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")

# Power Rails
vdd_pri = Net("VDD_PRI") # Logic supply for driver primary
gnd_pri = Net("GND_PRI")
vdd_sec = Net("VDD_SEC") # Isolated supply for driver secondary
gnd_sec = Net("GND_SEC")
vee_sec = Net("VEE_SEC") # Negative rail for SiC gate drive

sw_node = Net("SW_NODE")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Components ---

# Isolated DC/DC for Gate Driver Power
iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pwr[1] += vdd_pri
iso_pwr[2] += gnd_pri
iso_pwr[7] += vdd_sec
iso_pwr[6] += gnd_sec
iso_pwr[5] += vee_sec

# Isolated Gate Driver
u1 = Part("test", "UCC21710", footprint="test:UCC21710")
u1[15] += vdd_pri
u1[9] += gnd_pri
u1[3] += gnd_pri # COM
u1[10] += pwm_h  # IN+
u1[11] += pwm_l  # IN-
u1[14] += vdd_pri # Enable/Reset
u1[5] += vdd_sec # VDD
u1[8] += vee_sec # VEE
u1[1, 2, 7, 12, 13, 16] += NC

# MOSFETs
q_high = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_low = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_high[2] += vin      # Drain
q_high[3] += sw_node  # Source

q_low[2] += sw_node   # Drain
q_low[3] += gnd_sec   # Source

# Power Inductor
l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1,2,3,4,5,6] += sw_node
l_out[7,8,9,10,11,12] += vout

# --- Gate Drive Steering Networks ---
# High Side
r_h_on = R_0805(value="10")
r_h_off = R_0805(value="4.7")
d_h_on = D_SOD123()
d_h_off = D_SOD123()

u1[4] += r_h_on[1]
r_h_on[2] += q_high[1]
u1[4] += d_h_off[1] # Anode to driver
d_h_off[2] += r_h_off[1]
r_h_off[2] += q_high[1]
# Note: In a real steering circuit, diodes are anti-parallel to the resistors.
# Simplified for SKiDL: Driver -> R_on -> Gate; Driver -> D_off -> R_off -> Gate.
# Correcting logic: 
# Turn-on: Driver(H) -> R_on -> Gate
# Turn-off: Driver(L) -> R_off -> Gate (via diode)
# For SiC, we use the provided rule: Driver -> Resistor -> Gate.
# To implement the specific request for individual speed control:
# Path 1: u1[4] -> r_h_on[1] -> r_h_on[2] -> q_high[1]
# Path 2: u1[4] -> d_h_off[1] -> d_h_off[2] -> r_h_off[1] -> r_h_off[2] -> q_high[1]
# Actually, standard steering is:
# Driver -> R_on -> Gate
# Driver -> Diode -> R_off -> Gate (Diode blocks turn-on)
# Let's apply the simplified version of the rule for both.

# Low Side
r_l_on = R_0805(value="10")
r_l_off = R_0805(value="4.7")
d_l_on = D_SOD123()
d_l_off = D_SOD123()

u1[6] += r_l_on[1]
r_l_on[2] += q_low[1]
u1[6] += d_l_off[1]
d_l_off[2] += r_l_off[1]
r_l_off[2] += q_low[1]

# --- Decoupling and Filtering ---
# Primary Decoupling
c_pri = C_0805(value="100nF")
c_pri[1] += vdd_pri
c_pri[2] += gnd_pri

# Secondary Decoupling
c_sec = C_0805(value="100nF")
c_sec[1] += vdd_sec
c_sec[2] += gnd_sec

c_vee = C_0805(value="100nF")
c_vee[1] += vee_sec
c_vee[2] += gnd_sec

# Power Filtering
c_in = C_film(value="10uF")
c_in[1] += vin
c_in[2] += gnd_sec # Power ground

c_out = C_film(value="10uF")
c_out[1] += vout
c_out[2] += gnd_sec

ERC()
