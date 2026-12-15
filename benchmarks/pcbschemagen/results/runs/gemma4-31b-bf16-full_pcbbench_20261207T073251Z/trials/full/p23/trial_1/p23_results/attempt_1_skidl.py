from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vcc_pri = Net("VCC_PRI")

# PWM Inputs
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Outputs
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")
grid_l = Net("GRID_L")
grid_n = Net("GRID_N")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123") # Using D_SOD123 for gate diodes

# --- Power Supply: Primary Buck ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC # EN floating defaults to enabled
# Simplified buck feedback and boot for schematic representation
l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
c_buck = C_0805(value="100uF")
u_buck[2] += l_buck[1]
l_buck[2] += vcc_pri
c_buck[1] += vcc_pri
c_buck[2] += gnd_pri
# Feedback divider for 5V or 12V (simplified)
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vcc_pri += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri
# Boot cap
c_boot = C_0805(value="100nF")
u_buck[6] += c_boot[1]
c_boot[2] += u_buck[2]

# --- MOSFETs and Drivers Helper Function ---
def create_half_bridge_leg(pwm_h, pwm_l, vsw_node, leg_id):
    # Grounds
    gnd_hs = Net(f"GND_HS_{leg_id}")
    gnd_ls = Net(f"GND_LS_{leg_id}")
    
    # MOSFETs
    q_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    
    q_h[2] += vin
    q_h[3] += vsw_node
    q_l[2] += vsw_node
    q_l[3] += gnd_pri # Low side source to primary GND (or dedicated LS GND)
    # Since q_l[3] is the reference for the LS driver, we use it as gnd_ls
    gnd_ls += q_l[3]

    # Drivers
    u_drv_h = Part("test", "UCC21710", footprint="test:UCC21710")
    u_drv_l = Part("test", "UCC21710", footprint="test:UCC21710")
    
    # Primary side connections
    for drv in [u_drv_h, u_drv_l]:
        drv[15] += vcc_pri
        drv[9] += gnd_pri
        drv[14] += vcc_pri # Enable
        # Decoupling
        c_dec = C_0805(value="100nF")
        drv[15] += c_dec[1]
        c_dec[2] += gnd_pri

    u_drv_h[10] += pwm_h
    u_drv_l[10] += pwm_l
    
    # Secondary side power
    def add_iso_power(drv, gnd_sec):
        iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
        iso[1] += vcc_pri
        iso[2] += gnd_pri
        iso[7] += drv[5] # +VOUT -> VDD
        iso[6] += gnd_sec # 0V -> GND_SEC
        iso[5] += drv[8] # -VOUT -> VEE
        # Decoupling
        c_vdd = C_0805(value="100nF")
        c_vdd[1] += drv[5]
        c_vdd[2] += gnd_sec
        
    add_iso_power(u_drv_h, gnd_hs)
    add_iso_power(u_drv_l, gnd_ls)
    
    u_drv_h[3] += gnd_hs
    u_drv_l[3] += gnd_ls

    # Gate Drive Circuitry (Separate On/Off)
    def connect_gate(drv, q):
        # Turn-on path
        r_on = R_0805(value="10")
        # Turn-off path
        r_off = R_0805(value="4.7")
        d_off = D_SOD123()
        
        drv[4] += r_on[1]
        drv[4] += d_off[1] # Anode to driver output
        d_off[2] += r_off[1]
        
        r_on[2] += q[1]
        r_off[2] += q[1]

    connect_gate(u_drv_h, q_h)
    connect_gate(u_drv_l, q_l)
    
    # Unused pins
    for drv in [u_drv_h, u_drv_l]:
        drv[1], drv[2], drv[7], drv[11], drv[12], drv[13], drv[16] += NC

# Instantiate legs
create_half_bridge_leg(pwm_1h, pwm_1l, vsw_1, "1")
create_half_bridge_leg(pwm_2h, pwm_2l, vsw_2, "2")

# Output Filter (Simple L-C)
l_out1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out1[1,2,3,4,5,6] += vsw_1
l_out1[7,8,9,10,11,12] += grid_l

l_out2 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out2[1,2,3,4,5,6] += vsw_2
l_out2[7,8,9,10,11,12] += grid_n

ERC()
