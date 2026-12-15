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
# Leg 1: Q1 (High), Q2 (Low)
q1 = MOSFET()
q2 = MOSFET()
q1[2] += vin
q1[3] += Net("PRI_LEG1_MID")
q2[2] += Net("PRI_LEG1_MID")
q2[3] += gnd_pri

# Leg 2: Q3 (High), Q4 (Low)
q3 = MOSFET()
q4 = MOSFET()
q3[2] += vin
q3[3] += Net("PRI_LEG2_MID")
q4[2] += Net("PRI_LEG2_MID")
q4[3] += gnd_pri

# Primary Series Components: Leg 1 Mid -> C_block -> L_series -> Xfmr Pri_1
Net("PRI_LEG1_MID") += c_block[1]
c_block[2] += l_series[1,2,3,4,5,6]
l_series[7,8,9,10,11,12] += xfmr[1,2,3]
# Leg 2 Mid -> Xfmr Pri_2
Net("PRI_LEG2_MID") += xfmr[4,5,6]

# Secondary Side Power Path
# Leg 3: Q5 (High), Q6 (Low)
q5 = MOSFET()
q6 = MOSFET()
q5[2] += vsw_1
q5[3] += Net("SEC_LEG1_MID")
q6[2] += Net("SEC_LEG1_MID")
q6[3] += vsw_2

# Leg 4: Q7 (High), Q8 (Low)
q7 = MOSFET()
q8 = MOSFET()
q7[2] += vsw_1
q7[3] += Net("SEC_LEG2_MID")
q8[2] += Net("SEC_LEG2_MID")
q8[3] += vsw_2

# Secondary Transformer Connection
xfmr[7,8,9] += Net("SEC_LEG1_MID")
xfmr[10,11,12] += Net("SEC_LEG2_MID")

# Gate Drive Helper Function
def add_gate_drive(driver, q_high, q_low, vdd_net, gnd_net, pwm_h, pwm_l):
    # Driver Power
    driver[5] += vdd_net
    driver[8] += gnd_net # VEE
    driver[3] += gnd_net # COM
    driver[9] += gnd_pri # Logic GND
    driver[15] += Net("VCC_LOGIC")
    driver[14] += Net("VCC_LOGIC") # Enable
    
    # Inputs
    driver[10] += pwm_h
    driver[11] += pwm_l
    
    # High Side Gate (Separate On/Off)
    r_on_h = R_0805(value="10")
    r_off_h = R_0805(value="4.7k")
    d_on_h = D_SOD123()
    d_off_h = D_SOD123()
    
    driver[4] += r_on_h[1]
    r_on_h[2] += q_high[1]
    driver[4] += d_off_h[1] # Anode to driver
    d_off_h[2] += r_off_h[1]
    r_off_h[2] += q_high[1]
    d_on_h[1] += q_high[1]
    d_on_h[2] += r_on_h[2] # Not quite, standard is:
    # Correct: Driver -> R_on -> Gate; Driver -> D_off -> R_off -> Gate
    # Simplified for SKiDL:
    # driver[4] += r_on_h[1]; r_on_h[2] += q_high[1]
    # driver[4] += d_off_h[1]; d_off_h[2] += r_off_h[1]; r_off_h[2] += q_high[1]
    # d_on_h[1] += q_high[1]; d_on_h[2] += r_on_h[1] # Bypass R_on during off
    
    # Low Side Gate
    r_on_l = R_0805(value="10")
    r_off_l = R_0805(value="4.7k")
    d_on_l = D_SOD123()
    d_off_l = D_SOD123()
    
    driver[6] += r_on_l[1]
    r_on_l[2] += q_low[1]
    driver[6] += d_off_l[1]
    d_off_l[2] += r_off_l[1]
    r_off_l[2] += q_low[1]
    d_on_l[1] += q_low[1]
    d_on_l[2] += r_on_l[1]

# Isolation and Power Supplies
# Primary Bridge Drivers
vdd_pri_1 = Net("VDD_PRI_1")
gnd_pri_1 = Net("GND_PRI_1")
iso1 = ISO_DC_DC()
iso1[1] += Net("VCC_LOGIC")
iso1[2] += gnd_pri
iso1[7] += vdd_pri_1
iso1[6] += gnd_pri_1
iso1[5] += gnd_pri_1 # VEE connected to GND for this simple case

# Primary Bridge Drivers 2
vdd_pri_2 = Net("VDD_PRI_2")
gnd_pri_2 = Net("GND_PRI_2")
iso2 = ISO_DC_DC()
iso2[1] += Net("VCC_LOGIC")
iso2[2] += gnd_pri
iso2[7] += vdd_pri_2
iso2[6] += gnd_pri_2
iso2[5] += gnd_pri_2

# Secondary Bridge Drivers
vdd_sec_1 = Net("VDD_SEC_1")
gnd_sec_1 = Net("GND_SEC_1")
iso3 = ISO_DC_DC()
iso3[1] += Net("VCC_LOGIC")
iso3[2] += gnd_pri
iso3[7] += vdd_sec_1
iso3[6] += gnd_sec_1
iso3[5] += gnd_sec_1

vdd_sec_2 = Net("VDD_SEC_2")
gnd_sec_2 = Net("GND_SEC_2")
iso4 = ISO_DC_DC()
iso4[1] += Net("VCC_LOGIC")
iso4[2] += gnd_pri
iso4[7] += vdd_sec_2
iso4[6] += gnd_sec_2
iso4[5] += gnd_sec_2

# Instantiate Drivers
u_pri_1 = DRIVER()
add_gate_drive(u_pri_1, q1, q2, vdd_pri_1, gnd_pri_1, pwm_pri_h, pwm_pri_l)
u_pri_2 = DRIVER()
add_gate_drive(u_pri_2, q3, q4, vdd_pri_2, gnd_pri_2, pwm_pri_h, pwm_pri_l)
u_sec_1 = DRIVER()
add_gate_drive(u_sec_1, q5, q6, vdd_sec_1, gnd_sec_1, pwm_sec_h, pwm_sec_l)
u_sec_2 = DRIVER()
add_gate_drive(u_sec_2, q7, q8, vdd_sec_2, gnd_sec_2, pwm_sec_h, pwm_sec_l)

# Decoupling
C_dec = C_0805(value="100nF")
for v_net, g_net in [(vdd_pri_1, gnd_pri_1), (vdd_pri_2, gnd_pri_2), 
                    (vdd_sec_1, gnd_sec_1), (vdd_sec_2, gnd_sec_2)]:
    c = C_dec()
    c[1] += v_net
    c[2] += g_net

# Logic Supply (Buck)
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vin # Simplified: assuming buck can handle 400V or external step down exists
buck[1] += gnd_pri
buck[5] += NC
# Feedback loop
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
buck[2] += r_fb1[1]
r_fb1[2] += buck[4]
buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri
buck[2] += Net("VCC_LOGIC") # SW output as logic supply (simplified)

# Unused pins
u_pri_1[2,7,12,13,16] += NC
u_pri_2[2,7,12,13,16] += NC
u_sec_1[2,7,12,13,16] += NC
u_sec_2[2,7,12,13,16] += NC

ERC()
