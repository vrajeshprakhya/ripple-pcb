from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_logic = Net("VDD_LOGIC")

# PWM Inputs
pwm_pri_h = Net("PWM_PRI_H")
pwm_pri_l = Net("PWM_PRI_L")
pwm_sec_h = Net("PWM_SEC_H")
pwm_sec_l = Net("PWM_SEC_L")

# Transformer Ports
trans_p1 = Net("TRANS_P1")
trans_p2 = Net("TRANS_P2")
trans_s1 = Net("TRANS_S1")
trans_s2 = Net("TRANS_S2")

# Output Ports
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_power = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")
DRIVER = Part("test", "UCC21710", TEMPLATE, footprint="test:UCC21710")
ISO_DC = Part("test", "MGJ2D121505SC", TEMPLATE, footprint="test:MGJ2D121505SC")
BUCK = Part("test", "TPS54302", TEMPLATE, footprint="test:TPS54302")

# --- Power Supply ---
u_buck = BUCK()
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC
u_buck[2] += vdd_logic

# Feedback divider for TPS54302
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="4.7k")
u_buck[4] += r_fb1[1]
r_fb1[2] += r_fb2[1]
r_fb2[2] += gnd_pri

# Bootstrap capacitor - Explicitly connect both pins to fix ERC
c_boot = C_0805(value="100nF")
u_buck[6] += c_boot[1]
c_boot[2] += vdd_logic

# Input decoupling for buck
c_vin_dec = C_0805(value="10uF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

# --- Helper function for Gate Drive with separate On/Off resistors ---
def create_gate_drive(driver_pin, mosfet_gate):
    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7")
    d_off = Part("test", "D", footprint="test:D_SOD123")
    
    driver_pin += r_on[1]
    driver_pin += r_off[1]
    
    r_on[2] += mosfet_gate
    r_off[2] += d_off[1] # Anode
    d_off[2] += mosfet_gate # Cathode

# --- Bridge Implementation ---
def create_half_bridge(vin_net, gnd_net, pwm_net, out_net, domain_suffix):
    q_hi = MOSFET()
    q_lo = MOSFET()
    
    q_hi[2] += vin_net
    q_hi[3] += out_net
    q_lo[2] += out_net
    q_lo[3] += gnd_net
    
    drv = DRIVER()
    drv[15] += vdd_logic
    drv[9] += gnd_pri
    drv[14] += vdd_logic # Enable
    drv[10] += pwm_net
    drv[11] += NC
    
    # Mark all unused pins as NC for ERC
    drv[1] += NC   # AIN
    drv[2] += NC   # OC
    drv[7] += NC   # CLMPI
    drv[12] += NC  # RDY
    drv[13] += NC  # FLT
    drv[16] += NC  # APWM
    
    iso = ISO_DC()
    iso[1] += vdd_logic
    iso[2] += gnd_pri
    
    vdd_drv = Net(f"VDD_DRV_{domain_suffix}")
    gnd_drv = Net(f"GND_DRV_{domain_suffix}")
    vee_drv = Net(f"VEE_DRV_{domain_suffix}")
    
    iso[7] += vdd_drv
    iso[6] += gnd_drv
    iso[5] += vee_drv
    
    drv[5] += vdd_drv
    drv[3] += gnd_drv
    drv[8] += vee_drv
    
    # Decoupling - Explicitly connect both pins to fix ERC
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_drv
    c_dec[2] += gnd_drv
    
    create_gate_drive(drv[4], q_hi[1]) # OUTH
    create_gate_drive(drv[6], q_lo[1]) # OUTL
    
    return out_net

# --- Primary Side ---
mid_p1 = Net("MID_P1")
create_half_bridge(vin, gnd_pri, pwm_pri_h, mid_p1, "P1")

mid_p2 = Net("MID_P2")
create_half_bridge(vin, gnd_pri, pwm_pri_l, mid_p2, "P2")

c_block = C_film(value="1uF")
l_ser = L_power()
mid_p1 += c_block[1]
c_block[2] += l_ser[1,2,3,4,5,6] 
l_ser[7,8,9,10,11,12] += trans_p1
mid_p2 += trans_p2

# --- Secondary Side ---
mid_s1 = Net("MID_S1")
create_half_bridge(vsw_1, gnd_pri, pwm_sec_h, mid_s1, "S1")

mid_s2 = Net("MID_S2")
create_half_bridge(vsw_1, gnd_pri, pwm_sec_l, mid_s2, "S2")

mid_s1 += trans_s1
mid_s2 += trans_s2

# Connect output nodes
vsw_1 += mid_s1
vsw_2 += mid_s2

ERC()
