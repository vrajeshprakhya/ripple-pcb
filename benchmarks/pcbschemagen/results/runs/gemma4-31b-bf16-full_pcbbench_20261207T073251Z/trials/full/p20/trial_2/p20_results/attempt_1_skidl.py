from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
pwm_pri_h = Net("PWM_PRI_H")
pwm_pri_l = Net("PWM_PRI_L")
pwm_sec_h = Net("PWM_SEC_H")
pwm_sec_l = Net("PWM_SEC_L")

# Transformer Ports
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")
vsw_3 = Net("VSW_3") # Secondary side port 1
vsw_4 = Net("VSW_4") # Secondary side port 2

# Power Rails
vdd_logic = Net("VDD_LOGIC")
# Isolated rails will be created per driver group

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")
DRIVER = Part("test", "UCC21710", TEMPLATE, footprint="test:UCC21710")
ISO_DC_DC = Part("test", "MGJ2D121505SC", TEMPLATE, footprint="test:MGJ2D121505SC")

# --- Primary Power Supply (400V -> 12V for DC/DC) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC
# Simple buck config: feedback divider for 12V (simplified)
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
u_buck[2] += vdd_logic
vdd_logic += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri
c_buck_in = C_0805(value="10uF")
c_buck_in[1] += vin
c_buck_in[2] += gnd_pri
c_buck_out = C_0805(value="10uF")
c_buck_out[1] += vdd_logic
c_buck_out[2] += gnd_pri

# --- Helper function for Gate Drive with separate On/Off speed ---
def add_gate_drive(driver, mosfet, vdd_iso, gnd_iso, vee_iso):
    # Driver OUTH -> Gate
    r_on = R_0805(value="10")
    r_off = R_0805(value="10")
    d_on = D_BAT165()
    d_off = D_BAT165()
    
    # Turn-on path: Driver -> R_on -> Gate
    driver[4] += r_on[1]
    r_on[2] += mosfet[1]
    d_off[1] += r_on[1] # Bypass R_on for off
    d_off[2] += mosfet[1]
    
    # Turn-off path: Gate -> R_off -> Driver
    mosfet[1] += r_off[1]
    r_off[2] += driver[4]
    d_on[1] += r_off[1]
    d_on[2] += driver[4]

# --- Primary Bridge ---
# Leg 1
gnd_p_leg1 = Net("GND_P_LEG1")
vdd_p_leg1 = Net("VDD_P_LEG1")
vee_p_leg1 = Net("VEE_P_LEG1")

iso_p1 = ISO_DC_DC()
iso_p1[1] += vdd_logic
iso_p1[2] += gnd_pri
iso_p1[7] += vdd_p_leg1
iso_p1[6] += gnd_p_leg1
iso_p1[5] += vee_p_leg1

u_p1_h = DRIVER()
u_p1_h[15] += vdd_logic
u_p1_h[9] += gnd_pri
u_p1_h[5] += vdd_p_leg1
u_p1_h[8] += vee_p_leg1
u_p1_h[3] += gnd_p_leg1
u_p1_h[10] += pwm_pri_h
u_p1_h[14] += vdd_logic
u_p1_h[11] += gnd_pri
u_p1_h[2] += NC
u_p1_h[1] += NC
u_p1_h[7] += NC
u_p1_h[12] += NC
u_p1_h[13] += NC
u_p1_h[16] += NC

q_p1_h = MOSFET()
q_p1_h[2] += vin
add_gate_drive(u_p1_h, q_p1_h, vdd_p_leg1, gnd_p_leg1, vee_p_leg1)
q_p1_h[3] += Net("P_MID1")

u_p1_l = DRIVER()
u_p1_l[15] += vdd_logic
u_p1_l[9] += gnd_pri
u_p1_l[5] += vdd_p_leg1
u_p1_l[8] += vee_p_leg1
u_p1_l[3] += gnd_p_leg1
u_p1_l[10] += pwm_pri_l
u_p1_l[14] += vdd_logic
u_p1_l[11] += gnd_pri
u_p1_l[2] += NC
u_p1_l[1] += NC
u_p1_l[7] += NC
u_p1_l[12] += NC
u_p1_l[13] += NC
u_p1_l[16] += NC

q_p1_l = MOSFET()
q_p1_l[2] += Net("P_MID1")
q_p1_l[3] += gnd_p_leg1
add_gate_drive(u_p1_l, q_p1_l, vdd_p_leg1, gnd_p_leg1, vee_p_leg1)

# Leg 2
gnd_p_leg2 = Net("GND_P_LEG2")
vdd_p_leg2 = Net("VDD_P_LEG2")
vee_p_leg2 = Net("VEE_P_LEG2")

iso_p2 = ISO_DC_DC()
iso_p2[1] += vdd_logic
iso_p2[2] += gnd_pri
iso_p2[7] += vdd_p_leg2
iso_p2[6] += gnd_p_leg2
iso_p2[5] += vee_p_leg2

u_p2_h = DRIVER()
u_p2_h[15] += vdd_logic
u_p2_h[9] += gnd_pri
u_p2_h[5] += vdd_p_leg2
u_p2_h[8] += vee_p_leg2
u_p2_h[3] += gnd_p_leg2
u_p2_h[10] += pwm_pri_h
u_p2_h[14] += vdd_logic
u_p2_h[11] += gnd_pri
u_p2_h[2] += NC
u_p2_h[1] += NC
u_p2_h[7] += NC
u_p2_h[12] += NC
u_p2_h[13] += NC
u_p2_h[16] += NC

q_p2_h = MOSFET()
q_p2_h[2] += vin
add_gate_drive(u_p2_h, q_p2_h, vdd_p_leg2, gnd_p_leg2, vee_p_leg2)
q_p2_h[3] += Net("P_MID2")

u_p2_l = DRIVER()
u_p2_l[15] += vdd_logic
u_p2_l[9] += gnd_pri
u_p2_l[5] += vdd_p_leg2
u_p2_l[8] += vee_p_leg2
u_p2_l[3] += gnd_p_leg2
u_p2_l[10] += pwm_pri_l
u_p2_l[14] += vdd_logic
u_p2_l[11] += gnd_pri
u_p2_l[2] += NC
u_p2_l[1] += NC
u_p2_l[7] += NC
u_p2_l[12] += NC
u_p2_l[13] += NC
u_p2_l[16] += NC

q_p2_l = MOSFET()
q_p2_l[2] += Net("P_MID2")
q_p2_l[3] += gnd_p_leg2
add_gate_drive(u_p2_l, q_p2_l, vdd_p_leg2, gnd_p_leg2, vee_p_leg2)

# Primary Series Components
c_block = Part("test", "C_film", footprint="test:C_film")
l_series = Part("test", "Inductor_power", footprint="test:Inductor_power")
# Connect Leg 1 Mid -> C_film -> L_series -> Transformer Port 1
Net("P_MID1") += c_block[1]
c_block[2] += l_series[1,2,3,4,5,6]
l_series[7,8,9,10,11,12] += vsw_1
# Connect Leg 2 Mid -> Transformer Port 2
Net("P_MID2") += vsw_2

# --- Secondary Bridge ---
# Leg 1
gnd_s_leg1 = Net("GND_S_LEG1")
vdd_s_leg1 = Net("VDD_S_LEG1")
vee_s_leg1 = Net("VEE_S_LEG1")

iso_s1 = ISO_DC_DC()
iso_s1[1] += vdd_logic
iso_s1[2] += gnd_pri
iso_s1[7] += vdd_s_leg1
iso_s1[6] += gnd_s_leg1
iso_s1[5] += vee_s_leg1

u_s1_h = DRIVER()
u_s1_h[15] += vdd_logic
u_s1_h[9] += gnd_pri
u_s1_h[5] += vdd_s_leg1
u_s1_h[8] += vee_s_leg1
u_s1_h[3] += gnd_s_leg1
u_s1_h[10] += pwm_sec_h
u_s1_h[14] += vdd_logic
u_s1_h[11] += gnd_pri
u_s1_h[2] += NC
u_s1_h[1] += NC
u_s1_h[7] += NC
u_s1_h[12] += NC
u_s1_h[13] += NC
u_s1_h[16] += NC

q_s1_h = MOSFET()
q_s1_h[2] += vsw_3
add_gate_drive(u_s1_h, q_s1_h, vdd_s_leg1, gnd_s_leg1, vee_s_leg1)
q_s1_h[3] += Net("S_MID1")

u_s1_l = DRIVER()
u_s1_l[15] += vdd_logic
u_s1_l[9] += gnd_pri
u_s1_l[5] += vdd_s_leg1
u_s1_l[8] += vee_s_leg1
u_s1_l[3] += gnd_s_leg1
u_s1_l[10] += pwm_sec_l
u_s1_l[14] += vdd_logic
u_s1_l[11] += gnd_pri
u_s1_l[2] += NC
u_s1_l[1] += NC
u_s1_l[7] += NC
u_s1_l[12] += NC
u_s1_l[13] += NC
u_s1_l[16] += NC

q_s1_l = MOSFET()
q_s1_l[2] += Net("S_MID1")
q_s1_l[3] += gnd_s_leg1
add_gate_drive(u_s1_l, q_s1_l, vdd_s_leg1, gnd_s_leg1, vee_s_leg1)

# Leg 2
gnd_s_leg2 = Net("GND_S_LEG2")
vdd_s_leg2 = Net("VDD_S_LEG2")
vee_s_leg2 = Net("VEE_S_LEG2")

iso_s2 = ISO_DC_DC()
iso_s2[1] += vdd_logic
iso_s2[2] += gnd_pri
iso_s2[7] += vdd_s_leg2
iso_s2[6] += gnd_s_leg2
iso_s2[5] += vee_s_leg2

u_s2_h = DRIVER()
u_s2_h[15] += vdd_logic
u_s2_h[9] += gnd_pri
u_s2_h[5] += vdd_s_leg2
u_s2_h[8] += vee_s_leg2
u_s2_h[3] += gnd_s_leg2
u_s2_h[10] += pwm_sec_h
u_s2_h[14] += vdd_logic
u_s2_h[11] += gnd_pri
u_s2_h[2] += NC
u_s2_h[1] += NC
u_s2_h[7] += NC
u_s2_h[12] += NC
u_s2_h[13] += NC
u_s2_h[16] += NC

q_s2_h = MOSFET()
q_s2_h[2] += vsw_4
add_gate_drive(u_s2_h, q_s2_h, vdd_s_leg2, gnd_s_leg2, vee_s_leg2)
q_s2_h[3] += Net("S_MID2")

u_s2_l = DRIVER()
u_s2_l[15] += vdd_logic
u_s2_l[9] += gnd_pri
u_s2_l[5] += vdd_s_leg2
u_s2_l[8] += vee_s_leg2
u_s2_l[3] += gnd_s_leg2
u_s2_l[10] += pwm_sec_l
u_s2_l[14] += vdd_logic
u_s2_l[11] += gnd_pri
u_s2_l[2] += NC
u_s2_l[1] += NC
u_s2_l[7] += NC
u_s2_l[12] += NC
u_s2_l[13] += NC
u_s2_l[16] += NC

q_s2_l = MOSFET()
q_s2_l[2] += Net("S_MID2")
q_s2_l[3] += gnd_s_leg2
add_gate_drive(u_s2_l, q_s2_l, vdd_s_leg2, gnd_s_leg2, vee_s_leg2)

# Output Nodes
Net("S_MID1") += Net("VSW_1_OUT")
Net("S_MID2") += Net("VSW_2_OUT")

# --- Decoupling ---
# Every IC needs 100nF
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vdd_logic
c_dec1[2] += gnd_pri

# Driver decoupling
def add_driver_caps(vdd, gnd, vee):
    c1 = C_0805(value="1uF")
    c1[1] += vdd
    c1[2] += gnd
    c2 = C_0805(value="1uF")
    c2[1] += gnd
    c2[2] += vee

add_driver_caps(vdd_p_leg1, gnd_p_leg1, vee_p_leg1)
add_driver_caps(vdd_p_leg2, gnd_p_leg2, vee_p_leg2)
add_driver_caps(vdd_s_leg1, gnd_s_leg1, vee_s_leg1)
add_driver_caps(vdd_s_leg2, gnd_s_leg2, vee_s_leg2)

ERC()
