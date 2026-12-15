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
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")
DRIVER = Part("test", "UCC21710", TEMPLATE, footprint="test:UCC21710")
ISODCDC = Part("test", "MGJ2D121505SC", TEMPLATE, footprint="test:MGJ2D121505SC")

# --- Power Supply Section ---
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vin
buck[1] += gnd_pri
buck[2] += vdd_logic 
buck[4] += vdd_logic 
buck[5] += NC
buck[6] += NC
c_buck_out = C_0805(value="10uF")
c_buck_out[1] += vdd_logic
c_buck_out[2] += gnd_pri

# --- Helper Function for Gate Drive with Speed Control ---
def add_gate_drive(driver, mos):
    # Turn-on path: Driver -> R_on -> Gate
    r_on = R_0805(value="4.7")
    d_on = D_SOD123()
    # Turn-off path: Driver -> R_off -> Gate
    r_off = R_0805(value="10")
    d_off = D_SOD123()
    
    # Driver output (OUTH pin 4)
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
q_p_a1 = MOSFET() 
q_p_a2 = MOSFET() 
u_p_a_h = DRIVER()
u_p_a_l = DRIVER()
iso_p_a = ISODCDC()
iso_p_a[1] += vdd_logic
iso_p_a[2] += gnd_pri
vdd_p_a = Net("VDD_P_A")
gnd_p_a = Net("GND_P_A")
iso_p_a[7] += vdd_p_a
iso_p_a[6] += gnd_p_a
iso_p_a[5] += gnd_p_a

for drv in [u_p_a_h, u_p_a_l]:
    drv[15] += vdd_logic
    drv[9] += gnd_pri
    drv[5] += vdd_p_a
    drv[3] += gnd_p_a
    drv[8] += gnd_p_a
    drv[14] += vdd_logic
    drv[1] += NC
    drv[2] += NC
    drv[7] += NC
    drv[12] += NC
    drv[13] += NC
    drv[16] += NC

u_p_a_h[10] += pwm_pri_h
u_p_a_l[10] += pwm_pri_l
add_gate_drive(u_p_a_h, q_p_a1)
add_gate_drive(u_p_a_l, q_p_a2)

q_p_a1[2] += vin
q_p_a1[3] += Net("MID_P_A")
q_p_a2[2] += Net("MID_P_A")
q_p_a2[3] += gnd_pri

# Leg B
q_p_b1 = MOSFET()
q_p_b2 = MOSFET()
u_p_b_h = DRIVER()
u_p_b_l = DRIVER()
iso_p_b = ISODCDC()
iso_p_b[1] += vdd_logic
iso_p_b[2] += gnd_pri
vdd_p_b = Net("VDD_P_B")
gnd_p_b = Net("GND_P_B")
iso_p_b[7] += vdd_p_b
iso_p_b[6] += gnd_p_b
iso_p_b[5] += gnd_p_b

for drv in [u_p_b_h, u_p_b_l]:
    drv[15] += vdd_logic
    drv[9] += gnd_pri
    drv[5] += vdd_p_b
    drv[3] += gnd_p_b
    drv[8] += gnd_p_b
    drv[14] += vdd_logic
    drv[1] += NC
    drv[2] += NC
    drv[7] += NC
    drv[12] += NC
    drv[13] += NC
    drv[16] += NC

u_p_b_h[10] += pwm_pri_h
u_p_b_l[10] += pwm_pri_l
add_gate_drive(u_p_b_h, q_p_b1)
add_gate_drive(u_p_b_l, q_p_b2)

q_p_b1[2] += vin
q_p_b1[3] += Net("MID_P_B")
q_p_b2[2] += Net("MID_P_B")
q_p_b2[3] += gnd_pri

# Primary Interconnect
c_block = C_film(value="1uF")
l_series = Inductor_power()
Net("MID_P_A") += c_block[1]
c_block[2] += l_series[1]
l_series[2] += l_series[1]
l_series[3] += l_series[1]
l_series[4] += l_series[1]
l_series[5] += l_series[1]
l_series[6] += l_series[1]
l_series[7] += tf_pri_1
l_series[8] += tf_pri_1
l_series[9] += tf_pri_1
l_series[10] += tf_pri_1
l_series[11] += tf_pri_1
l_series[12] += tf_pri_1
Net("MID_P_B") += tf_pri_2

# --- Secondary Bridge ---
# Leg S1
q_s_a1 = MOSFET()
q_s_a2 = MOSFET()
u_s_a_h = DRIVER()
u_s_a_l = DRIVER()
iso_s_a = ISODCDC()
iso_s_a[1] += vdd_logic
iso_s_a[2] += gnd_pri
vdd_s_a = Net("VDD_S_A")
gnd_s_a = Net("GND_S_A")
iso_s_a[7] += vdd_s_a
iso_s_a[6] += gnd_s_a
iso_s_a[5] += gnd_s_a

for drv in [u_s_a_h, u_s_a_l]:
    drv[15] += vdd_logic
    drv[9] += gnd_pri
    drv[5] += vdd_s_a
    drv[3] += gnd_s_a
    drv[8] += gnd_s_a
    drv[14] += vdd_logic
    drv[1] += NC
    drv[2] += NC
    drv[7] += NC
    drv[12] += NC
    drv[13] += NC
    drv[16] += NC

u_s_a_h[10] += pwm_sec_h
u_s_a_l[10] += pwm_sec_l
add_gate_drive(u_s_a_h, q_s_a1)
add_gate_drive(u_s_a_l, q_s_a2)

q_s_a1[2] += tf_sec_1
q_s_a1[3] += Net("MID_S_A")
q_s_a2[2] += Net("MID_S_A")
q_s_a2[3] += tf_sec_2

# Leg S2
q_s_b1 = MOSFET()
q_s_b2 = MOSFET()
u_s_b_h = DRIVER()
u_s_b_l = DRIVER()
iso_s_b = ISODCDC()
iso_s_b[1] += vdd_logic
iso_s_b[2] += gnd_pri
vdd_s_b = Net("VDD_S_B")
gnd_s_b = Net("GND_S_B")
iso_s_b[7] += vdd_s_b
iso_s_b[6] += gnd_s_b
iso_s_b[5] += gnd_s_b

for drv in [u_s_b_h, u_s_b_l]:
    drv[15] += vdd_logic
    drv[9] += gnd_pri
    drv[5] += vdd_s_b
    drv[3] += gnd_s_b
    drv[8] += gnd_s_b
    drv[14] += vdd_logic
    drv[1] += NC
    drv[2] += NC
    drv[7] += NC
    drv[12] += NC
    drv[13] += NC
    drv[16] += NC

u_s_b_h[10] += pwm_sec_h
u_s_b_l[10] += pwm_sec_l
add_gate_drive(u_s_b_h, q_s_b1)
add_gate_drive(u_s_b_l, q_s_b2)

q_s_b1[2] += tf_sec_1
q_s_b1[3] += Net("MID_S_B")
q_s_b2[2] += Net("MID_S_B")
q_s_b2[3] += tf_sec_2

# Output terminals
Net("MID_S_A") += vsw_1
Net("MID_S_B") += vsw_2

# Decoupling
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vdd_p_a
c_dec1[2] += gnd_p_a
c_dec2 = C_0805(value="100nF")
c_dec2[1] += vdd_p_b
c_dec2[2] += gnd_p_b
c_dec3 = C_0805(value="100nF")
c_dec3[1] += vdd_s_a
c_dec3[2] += gnd_s_a
c_dec4 = C_0805(value="100nF")
c_dec4[1] += vdd_s_b
c_dec4[2] += gnd_s_b

ERC()
