from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_logic = Net("VDD_LOGIC") # 12V from Buck

# PWM Inputs
pwm_pri_h = Net("PWM_PRI_H")
pwm_pri_l = Net("PWM_PRI_L")
pwm_sec_h = Net("PWM_SEC_H")
pwm_sec_l = Net("PWM_SEC_L")

# Transformer Ports
tf_pri_1 = Net("TF_PRI_1")
tf_pri_2 = Net("TF_PRI_2")
tf_sec_1 = Net("TF_SEC_1")
tf_sec_2 = Net("TF_SEC_2")

# Output
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123") # Using D for gate speed control
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")
DRIVER = Part("test", "UCC21710", TEMPLATE, footprint="test:UCC21710")
ISODCDC = Part("test", "MGJ2D121505SC", TEMPLATE, footprint="test:MGJ2D121505SC")

# --- Power Supply Section ---
# Buck converter to create 12V for DC/DCs
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vin
buck[1] += gnd_pri
buck[2] += vdd_logic # Simplified: SW as output for logic rail
buck[4] += vdd_logic # Feedback loop simplified
buck[5] += NC
buck[6] += NC
C_0805(value="10uF")[1] += vdd_logic
C_0805(value="10uF")[2] += gnd_pri

# --- Helper Function for Gate Drive with Speed Control ---
def add_gate_drive(driver, mos, vdd_drv, gnd_drv):
    # Turn-on path: Driver -> R_on -> Gate
    r_on = R_0805(value="4.7k")
    d_on = D_SOD123()
    # Turn-off path: Driver -> R_off -> Gate
    r_off = R_0805(value="10k")
    d_off = D_SOD123()
    
    # Driver output to resistors
    # UCC21710: OUTH=4, OUTL=6
    # We assume driver is configured for one MOSFET
    # For simplicity in this template, we map OUTH to the MOSFET
    driver[4] += r_on[1]
    driver[4] += d_off[1]
    
    r_on[2] += mos[1]
    d_off[2] += mos[1]
    
    driver[4] += r_off[1]
    driver[4] += d_on[1]
    
    r_off[2] += mos[1]
    d_on[2] += mos[1]

# --- Primary Bridge ---
# Leg A
q_p_a1 = MOSFET() # High
q_p_a2 = MOSFET() # Low
u_p_a = DRIVER()
# Power for Leg A
iso_p_a = ISODCDC()
iso_p_a[1] += vdd_logic
iso_p_a[2] += gnd_pri
vdd_p_a = Net("VDD_P_A")
gnd_p_a = Net("GND_P_A")
iso_p_a[7] += vdd_p_a
iso_p_a[6] += gnd_p_a
iso_p_a[5] += gnd_p_a # VEE tied to GND for simplicity

u_p_a[15] += vdd_logic
u_p_a[9] += gnd_pri
u_p_a[5] += vdd_p_a
u_p_a[3] += gnd_p_a
u_p_a[8] += gnd_p_a
u_p_a[10] += pwm_pri_h
u_p_a[11] += pwm_pri_l
u_p_a[14] += vdd_logic
u_p_a[12] += NC
u_p_a[13] += NC
u_p_a[1] += NC
u_p_a[2] += NC
u_p_a[7] += NC
u_p_a[16] += NC

add_gate_drive(u_p_a, q_p_a1, vdd_p_a, gnd_p_a) # High side
# For the low side, usually a separate driver or complementary output
# Here we use a second driver for the low side for full control
u_p_a_low = DRIVER()
u_p_a_low[15] += vdd_logic
u_p_a_low[9] += gnd_pri
u_p_a_low[5] += vdd_p_a
u_p_a_low[3] += gnd_p_a
u_p_a_low[8] += gnd_p_a
u_p_a_low[10] += pwm_pri_l
u_p_a_low[14] += vdd_logic
add_gate_drive(u_p_a_low, q_p_a2, vdd_p_a, gnd_p_a)

q_p_a1[2] += vin
q_p_a1[3] += Net("MID_P_A")
q_p_a2[2] += Net("MID_P_A")
q_p_a2[3] += gnd_pri

# Leg B
q_p_b1 = MOSFET()
q_p_b2 = MOSFET()
u_p_b = DRIVER()
iso_p_b = ISODCDC()
iso_p_b[1] += vdd_logic
iso_p_b[2] += gnd_pri
vdd_p_b = Net("VDD_P_B")
gnd_p_b = Net("GND_P_B")
iso_p_b[7] += vdd_p_b
iso_p_b[6] += gnd_p_b
iso_p_b[5] += gnd_p_b

u_p_b[15] += vdd_logic
u_p_b[9] += gnd_pri
u_p_b[5] += vdd_p_b
u_p_b[3] += gnd_p_b
u_p_b[8] += gnd_p_b
u_p_b[10] += pwm_pri_h
u_p_b[14] += vdd_logic
add_gate_drive(u_p_b, q_p_b1, vdd_p_b, gnd_p_b)

u_p_b_low = DRIVER()
u_p_b_low[15] += vdd_logic
u_p_b_low[9] += gnd_pri
u_p_b_low[5] += vdd_p_b
u_p_b_low[3] += gnd_p_b
u_p_b_low[8] += gnd_p_b
u_p_b_low[10] += pwm_pri_l
u_p_b_low[14] += vdd_logic
add_gate_drive(u_p_b_low, q_p_b2, vdd_p_b, gnd_p_b)

q_p_b1[2] += vin
q_p_b1[3] += Net("MID_P_B")
q_p_b2[2] += Net("MID_P_B")
q_p_b2[3] += gnd_pri

# Primary Interconnect
# Leg A Midpoint -> DC Block Cap -> Inductor -> TF_PRI_1
c_block = C_film(value="1uF")
l_series = Inductor_power()
Net("MID_P_A") += c_block[1]
c_block[2] += l_series[1:6]
l_series[7:12] += tf_pri_1

# Leg B Midpoint -> TF_PRI_2
Net("MID_P_B") += tf_pri_2

# --- Secondary Bridge ---
gnd_sec = Net("GND_SEC")
# Leg S1
q_s_a1 = MOSFET()
q_s_a2 = MOSFET()
u_s_a = DRIVER()
iso_s_a = ISODCDC()
iso_s_a[1] += vdd_logic
iso_s_a[2] += gnd_pri
vdd_s_a = Net("VDD_S_A")
gnd_s_a = Net("GND_S_A")
iso_s_a[7] += vdd_s_a
iso_s_a[6] += gnd_s_a
iso_s_a[5] += gnd_s_a

u_s_a[15] += vdd_logic
u_s_a[9] += gnd_pri
u_s_a[5] += vdd_s_a
u_s_a[3] += gnd_s_a
u_s_a[8] += gnd_s_a
u_s_a[10] += pwm_sec_h
u_s_a[14] += vdd_logic
add_gate_drive(u_s_a, q_s_a1, vdd_s_a, gnd_s_a)

u_s_a_low = DRIVER()
u_s_a_low[15] += vdd_logic
u_s_a_low[9] += gnd_pri
u_s_a_low[5] += vdd_s_a
u_s_a_low[3] += gnd_s_a
u_s_a_low[8] += gnd_s_a
u_s_a_low[10] += pwm_sec_l
u_s_a_low[14] += vdd_logic
add_gate_drive(u_s_a_low, q_s_a2, vdd_s_a, gnd_s_a)

q_s_a1[2] += tf_sec_1
q_s_a1[3] += Net("MID_S_A")
q_s_a2[2] += Net("MID_S_A")
q_s_a2[3] += tf_sec_2

# Leg S2
q_s_b1 = MOSFET()
q_s_b2 = MOSFET()
u_s_b = DRIVER()
iso_s_b = ISODCDC()
iso_s_b[1] += vdd_logic
iso_s_b[2] += gnd_pri
vdd_s_b = Net("VDD_S_B")
gnd_s_b = Net("GND_S_B")
iso_s_b[7] += vdd_s_b
iso_s_b[6] += gnd_s_b
iso_s_b[5] += gnd_s_b

u_s_b[15] += vdd_logic
u_s_b[9] += gnd_pri
u_s_b[5] += vdd_s_b
u_s_b[3] += gnd_s_b
u_s_b[8] += gnd_s_b
u_s_b[10] += pwm_sec_h
u_s_b[14] += vdd_logic
add_gate_drive(u_s_b, q_s_b1, vdd_s_b, gnd_s_b)

u_s_b_low = DRIVER()
u_s_b_low[15] += vdd_logic
u_s_b_low[9] += gnd_pri
u_s_b_low[5] += vdd_s_b
u_s_b_low[3] += gnd_s_b
u_s_b_low[8] += gnd_s_b
u_s_b_low[10] += pwm_sec_l
u_s_b_low[14] += vdd_logic
add_gate_drive(u_s_b_low, q_s_b2, vdd_s_b, gnd_s_b)

q_s_b1[2] += tf_sec_1
q_s_b1[3] += Net("MID_S_B")
q_s_b2[2] += Net("MID_S_B")
q_s_b2[3] += tf_sec_2

# Output terminals
Net("MID_S_A") += vsw_1
Net("MID_S_B") += vsw_2

# Decoupling for all drivers
C_0805(value="100nF")[1] += vdd_p_a
C_0805(value="100nF")[2] += gnd_p_a
C_0805(value="100nF")[1] += vdd_p_b
C_0805(value="100nF")[2] += gnd_p_b
C_0805(value="100nF")[1] += vdd_s_a
C_0805(value="100nF")[2] += gnd_s_a
C_0805(value="100nF")[1] += vdd_s_b
C_0805(value="100nF")[2] += gnd_s_b

ERC()
