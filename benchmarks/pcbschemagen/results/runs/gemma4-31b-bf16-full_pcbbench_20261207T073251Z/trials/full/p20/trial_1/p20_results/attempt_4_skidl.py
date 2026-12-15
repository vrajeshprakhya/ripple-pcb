from skidl import *

# Nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
pwm_pri_h = Net("PWM_PRI_H")
pwm_pri_l = Net("PWM_PRI_L")
pwm_sec_h = Net("PWM_SEC_H")
pwm_sec_l = Net("PWM_SEC_L")
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")
vcc_logic = Net("VCC_LOGIC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
MOSFET = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
DRIVER = Part("test", "UCC21710", footprint="test:UCC21710")
ISO_DC_DC = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")

# Transformer and Inductor
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
l_series = Part("test", "Inductor_power", footprint="test:Inductor_power")
c_block = Part("test", "C_film", footprint="test:C_film")

# Primary Side Power Path
q1 = MOSFET()
q2 = MOSFET()
q1[2] += vin
q1[3] += Net("PRI_LEG1_MID")
q2[2] += Net("PRI_LEG1_MID")
q2[3] += gnd_pri

q3 = MOSFET()
q4 = MOSFET()
q3[2] += vin
q3[3] += Net("PRI_LEG2_MID")
q4[2] += Net("PRI_LEG2_MID")
q4[3] += gnd_pri

# Primary Series Components
# Fix: Use a temporary net variable instead of calling Net() inside augmented assignment
pri_leg1_mid = Net("PRI_LEG1_MID")
c_l_node = Net("C_L_NODE")

pri_leg1_mid += c_block[1]
c_block[2] += c_l_node
c_l_node += l_series[1,2,3,4,5,6]
l_series[7,8,9,10,11,12] += xfmr[1,2,3]
Net("PRI_LEG2_MID") += xfmr[4,5,6]

# Secondary Side Power Path
q5 = MOSFET()
q6 = MOSFET()
q5[2] += vsw_1
q5[3] += Net("SEC_LEG1_MID")
q6[2] += Net("SEC_LEG1_MID")
q6[3] += vsw_2

q7 = MOSFET()
q8 = MOSFET()
q7[2] += vsw_1
q7[3] += Net("SEC_LEG2_MID")
q8[2] += Net("SEC_LEG2_MID")
q8[3] += vsw_2

xfmr[7,8,9] += Net("SEC_LEG1_MID")
xfmr[10,11,12] += Net("SEC_LEG2_MID")

# Gate Drive Helper Logic
def setup_gate_drive(driver, q_high, q_low, vdd_net, gnd_net, pwm_h, pwm_l):
    driver[5] += vdd_net
    driver[8] += gnd_net
    driver[3] += gnd_net
    driver[9] += gnd_pri
    driver[15] += vcc_logic
    driver[14] += vcc_logic
    driver[10] += pwm_h
    driver[11] += pwm_l
    
    # High Side Gate
    r_on_h = R_0805(value="10")
    r_off_h = R_0805(value="47")
    d_on_h = D_SOD123()
    d_off_h = D_SOD123()
    driver[4] += r_on_h[1]
    r_on_h[2] += q_high[1]
    driver[4] += d_off_h[1]
    d_off_h[2] += r_off_h[1]
    r_off_h[2] += q_high[1]
    d_on_h[1] += q_high[1]
    d_on_h[2] += r_on_h[1]
    
    # Low Side Gate
    r_on_l = R_0805(value="10")
    r_off_l = R_0805(value="47")
    d_on_l = D_SOD123()
    d_off_l = D_SOD123()
    driver[6] += r_on_l[1]
    r_on_l[2] += q_low[1]
    driver[6] += d_off_l[1]
    d_off_l[2] += r_off_l[1]
    r_off_l[2] += q_low[1]
    d_on_l[1] += q_low[1]
    d_on_l[2] += r_on_l[1]

# Isolated Power Supplies
def setup_iso_power(name_prefix):
    vdd = Net(f"VDD_{name_prefix}")
    gnd = Net(f"GND_{name_prefix}")
    iso = ISO_DC_DC()
    iso[1] += vcc_logic
    iso[2] += gnd_pri
    iso[7] += vdd
    iso[6] += gnd
    iso[5] += gnd
    # Decoupling
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd
    c_dec[2] += gnd
    return vdd, gnd

vdd_p1, gnd_p1 = setup_iso_power("PRI1")
vdd_p2, gnd_p2 = setup_iso_power("PRI2")
vdd_s1, gnd_s1 = setup_iso_power("SEC1")
vdd_s2, gnd_s2 = setup_iso_power("SEC2")

# Instantiate Drivers
u_pri_1 = DRIVER()
setup_gate_drive(u_pri_1, q1, q2, vdd_p1, gnd_p1, pwm_pri_h, pwm_pri_l)
u_pri_2 = DRIVER()
setup_gate_drive(u_pri_2, q3, q4, vdd_p2, gnd_p2, pwm_pri_h, pwm_pri_l)
u_sec_1 = DRIVER()
setup_gate_drive(u_sec_1, q5, q6, vdd_s1, gnd_s1, pwm_sec_h, pwm_sec_l)
u_sec_2 = DRIVER()
setup_gate_drive(u_sec_2, q7, q8, vdd_s2, gnd_s2, pwm_sec_h, pwm_sec_l)

# Logic Supply (Buck)
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vin
buck[1] += gnd_pri
buck[5] += NC
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
buck[2] += r_fb1[1]
r_fb1[2] += buck[4]
buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri
buck[2] += vcc_logic

# Unused pins
for u in [u_pri_1, u_pri_2, u_sec_1, u_sec_2]:
    u[2,7,12,13,16] += NC

ERC()
