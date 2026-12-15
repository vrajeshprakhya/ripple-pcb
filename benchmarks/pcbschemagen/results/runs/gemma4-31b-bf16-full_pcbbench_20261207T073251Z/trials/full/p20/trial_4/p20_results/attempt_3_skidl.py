from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_logic = Net("VDD_LOGIC")

# Input PWMs
pwm_pri_h = Net("PWM_PRI_H")
pwm_pri_l = Net("PWM_PRI_L")
pwm_sec_h = Net("PWM_SEC_H")
pwm_sec_l = Net("PWM_SEC_L")

# Output Ports
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Transformer Ports
tf_pri_1 = Net("TF_PRI_1")
tf_pri_2 = Net("TF_PRI_2")
tf_sec_1 = Net("TF_SEC_1")
tf_sec_2 = Net("TF_SEC_2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
MOSFET = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
DRIVER = Part("test", "UCC21710", footprint="test:UCC21710")
ISO_DC_DC = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")

# --- Primary Power Supply (400V -> 12V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += vdd_logic 
u_buck[4] += vdd_logic 
u_buck[5] += NC
u_buck[6] += vdd_logic
c_buck_dec = C_0805(value="100nF")
c_buck_dec[1] += vdd_logic
c_buck_dec[2] += gnd_pri

# --- Bridge Helper Function ---
def create_half_bridge(pwm_h, pwm_l, v_high, v_low, bridge_id):
    # MOSFETs
    q_h = MOSFET()
    q_l = MOSFET()
    
    mid = Net(f"MID_{bridge_id}")
    q_h[2] += v_high
    q_h[3] += mid
    q_l[2] += mid
    q_l[3] += v_low
    
    # High Side Driver and Power
    drv_h = DRIVER()
    iso_h = ISO_DC_DC()
    gnd_h = Net(f"GND_{bridge_id}_H")
    vdd_h = Net(f"VDD_{bridge_id}_H")
    vee_h = Net(f"VEE_{bridge_id}_H")
    
    iso_h[1] += vdd_logic
    iso_h[2] += gnd_pri
    iso_h[7] += vdd_h
    iso_h[6] += gnd_h
    iso_h[5] += vee_h
    
    drv_h[15] += vdd_logic
    drv_h[9] += gnd_pri
    drv_h[14] += vdd_logic # EN
    drv_h[10] += pwm_h
    drv_h[11] += NC
    drv_h[5] += vdd_h
    drv_h[8] += vee_h
    drv_h[3] += gnd_h
    # Unused pins
    drv_h[1] += NC; drv_h[2] += NC; drv_h[7] += NC; drv_h[12] += NC; drv_h[13] += NC; drv_h[16] += NC
    
    # Gate Drive Circuit (Separate On/Off)
    r_on_h = R_0805(value="10")
    r_off_h = R_0805(value="10")
    d_on_h = D_SOD123()
    d_off_h = D_SOD123()
    
    drv_h[4] += r_on_h[1]
    r_on_h[2] += q_h[1]
    drv_h[4] += d_off_h[1] 
    d_off_h[2] += r_off_h[1]
    r_off_h[2] += q_h[1]
    q_h[1] += d_on_h[1]
    d_on_h[2] += drv_h[4]
    
    # Low Side Driver and Power
    drv_l = DRIVER()
    iso_l = ISO_DC_DC()
    gnd_l = Net(f"GND_{bridge_id}_L")
    vdd_l = Net(f"VDD_{bridge_id}_L")
    vee_l = Net(f"VEE_{bridge_id}_L")
    
    iso_l[1] += vdd_logic
    iso_l[2] += gnd_pri
    iso_l[7] += vdd_l
    iso_l[6] += gnd_l
    iso_l[5] += vee_l
    
    drv_l[15] += vdd_logic
    drv_l[9] += gnd_pri
    drv_l[14] += vdd_logic
    drv_l[10] += pwm_l
    drv_l[11] += NC
    drv_l[5] += vdd_l
    drv_l[8] += vee_l
    drv_l[3] += gnd_l
    # Unused pins
    drv_l[1] += NC; drv_l[2] += NC; drv_l[7] += NC; drv_l[12] += NC; drv_l[13] += NC; drv_l[16] += NC
    
    r_on_l = R_0805(value="10")
    r_off_l = R_0805(value="10")
    d_on_l = D_SOD123()
    d_off_l = D_SOD123()
    
    drv_l[4] += r_on_l[1]
    r_on_l[2] += q_l[1]
    drv_l[4] += d_off_l[1]
    d_off_l[2] += r_off_l[1]
    r_off_l[2] += q_l[1]
    q_l[1] += d_on_l[1]
    d_on_l[2] += drv_l[4]
    
    # Decoupling
    C_0805(value="100nF")[1] += vdd_h; C_0805(value="100nF")[2] += gnd_h
    C_0805(value="100nF")[1] += vdd_l; C_0805(value="100nF")[2] += gnd_l
    
    return mid

# --- Primary Side ---
pri_mid_1 = create_half_bridge(pwm_pri_h, pwm_pri_l, vin, gnd_pri, "P1")
pri_mid_2 = create_half_bridge(pwm_pri_h, pwm_pri_l, vin, gnd_pri, "P2")

c_block = Part("test", "C_film", footprint="test:C_film", value="1uF")
l_series = Part("test", "Inductor_power", footprint="test:Inductor_power")

pri_mid_1 += c_block[1]
c_block[2] += l_series[1,2,3,4,5,6]
l_series[7,8,9,10,11,12] += tf_pri_1
pri_mid_2 += tf_pri_2

# --- Secondary Side ---
# The secondary bridge rails are VSW_1 and VSW_2. 
# The low side sources of the secondary bridge are typically connected to a common secondary ground or the other rail.
# For a DAB, the secondary bridge is symmetric.
sec_mid_1 = create_half_bridge(pwm_sec_h, pwm_sec_l, vsw_1, vsw_2, "S1")
sec_mid_2 = create_half_bridge(pwm_sec_h, pwm_sec_l, vsw_1, vsw_2, "S2")

sec_mid_1 += tf_sec_1
sec_mid_2 += tf_sec_2

ERC()
