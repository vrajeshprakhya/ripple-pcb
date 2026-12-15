from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
gnd_pwr = Net("GND_PWR")
vcc_12v = Net("VCC_12V")

# Inputs
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")
pwm_3h = Net("PWM_3_H")
pwm_3l = Net("PWM_3_L")

# Outputs
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")
vsw_3 = Net("VSW_3")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Primary Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
# Fix: Decoupling on buck_vin
c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

# Fix: Use unique nets for unused pins to avoid role conflicts
u_buck[5] += Net("BUCK_EN_NC") 
u_buck[2] += Net("BUCK_SW")

# Bootstrap capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += u_buck[2]

# Buck filter
l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
l_buck[1] += u_buck[2]
l_buck[2] += vcc_12v
c_buck = C_0805(value="100uF")
c_buck[1] += vcc_12v
c_buck[2] += gnd_pri

# Feedback divider
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vcc_12v += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

# VCC Decoupling
c_vcc_dec = C_0805(value="100nF")
c_vcc_dec[1] += vcc_12v
c_vcc_dec[2] += gnd_pri

# --- Half-Bridge Implementation Function ---
def add_half_bridge(phase_idx, pwm_h, pwm_l, vsw_net):
    # Isolation Domain Nets
    gnd_sec = Net(f"GND_SEC_{phase_idx}")
    vdd_sec = Net(f"VDD_SEC_{phase_idx}")
    vee_sec = Net(f"VEE_SEC_{phase_idx}")

    # Isolated DC/DC
    iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_pwr[1] += vcc_12v
    iso_pwr[2] += gnd_pri
    iso_pwr[7] += vdd_sec
    iso_pwr[6] += gnd_sec
    iso_pwr[5] += vee_sec

    # Gate Driver
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vcc_12v
    drv[9] += gnd_pri
    drv[3] += gnd_pri
    drv[14] += vcc_12v # Enable high
    drv[10] += pwm_h
    drv[11] += pwm_l
    drv[5] += vdd_sec
    drv[8] += vee_sec
    
    # Fix: Use unique nets for unused pins to avoid role conflicts
    drv[12] += Net(f"RDY_{phase_idx}")
    drv[13] += Net(f"FLT_{phase_idx}")
    drv[1] += Net(f"AIN_{phase_idx}")
    drv[2] += Net(f"OC_{phase_idx}")
    drv[7] += Net(f"CLMPI_{phase_idx}")
    drv[16] += Net(f"APWM_{phase_idx}")
    
    # Decoupling for driver
    c_dec_pri = C_0805(value="100nF")
    c_dec_pri[1] += vcc_12v
    c_dec_pri[2] += gnd_pri
    c_dec_sec = C_0805(value="100nF")
    c_dec_sec[1] += vdd_sec
    c_dec_sec[2] += gnd_sec

    # MOSFETs
    q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    
    q_hs[2] += vin
    q_hs[3] += vsw_net
    q_ls[2] += vsw_net
    q_ls[3] += gnd_pwr

    # Gate Drive Circuitry (Independent On/Off)
    def connect_gate(drv_pin, q_gate):
        r_on = R_0805(value="10")
        r_off = R_0805(value="47")
        d_on = D_BAT165()
        d_off = D_BAT165()
        
        drv_pin += r_on[1]
        r_on[2] += q_gate
        drv_pin += r_off[1]
        r_off[2] += q_gate
        d_on[1] += r_on[2] # Cathode
        d_on[2] += drv_pin # Anode
        d_off[1] += drv_pin # Cathode
        d_off[2] += r_off[2] # Anode
        
    connect_gate(drv[4], q_hs[1]) # High side
    connect_gate(drv[6], q_ls[1]) # Low side

# Instantiate 3 phases
add_half_bridge(1, pwm_1h, pwm_1l, vsw_1)
add_half_bridge(2, pwm_2h, pwm_2l, vsw_2)
add_half_bridge(3, pwm_3h, pwm_3l, vsw_3)

ERC()
