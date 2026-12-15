from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
grid_l = Net("GRID_L")
grid_n = Net("GRID_N")

# PWM Inputs
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Switching Nodes
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Power Rails
vcc_pri = Net("VCC_PRI") # 12V for logic

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
L_PWR = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")

# --- Primary Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC
# Simplified buck feedback/boot for schematic representation
u_buck[2] += Net("BUCK_SW")
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[2]
c_boot[2] += u_buck[6]
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
u_buck[4] += r_fb1[1]
r_fb1[2] += r_fb2[1]
r_fb2[2] += gnd_pri
# Output filter for buck
l_buck = L_PWR()
l_buck[1,2,3,4,5,6] += u_buck[2]
l_buck[7,8,9,10,11,12] += vcc_pri
c_out_buck = C_0805(value="10uF")
c_out_buck[1] += vcc_pri
c_out_buck[2] += gnd_pri

# --- Half-Bridge Implementation Function ---
def add_half_bridge(pwm_h, pwm_l, vsw, id_suffix):
    # Ground domains
    gnd_hs = Net(f"GND_HS_{id_suffix}")
    gnd_ls = Net(f"GND_LS_{id_suffix}")
    vdd_hs = Net(f"VDD_HS_{id_suffix}")
    vee_hs = Net(f"VEE_HS_{id_suffix}")
    vdd_ls = Net(f"VDD_LS_{id_suffix}")
    vee_ls = Net(f"VEE_LS_{id_suffix}")

    # MOSFETs
    q_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_h[2] += vin
    q_h[3] += gnd_hs
    q_l[2] += vsw
    q_l[3] += gnd_ls
    
    # Connect mid-point
    vsw += q_h[3] # High side source is VSW
    # Correction: High side source is VSW, Low side drain is VSW
    q_h[3] += vsw
    q_l[2] += vsw

    # Drivers
    drv_h = Part("test", "UCC21710", footprint="test:UCC21710")
    drv_l = Part("test", "UCC21710", footprint="test:UCC21710")
    
    # Primary side connections
    for drv in [drv_h, drv_l]:
        drv[15] += vcc_pri
        drv[9] += gnd_pri
        drv[14] += vcc_pri # Enable high
        drv[12] += NC
        drv[13] += NC
        drv[1] += NC
        drv[2] += NC
        drv[7] += NC
    
    drv_h[10] += pwm_h
    drv_h[11] += gnd_pri
    drv_l[10] += pwm_l
    drv_l[11] += gnd_pri

    # Isolated Power
    iso_h = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_h[1] += vcc_pri
    iso_h[2] += gnd_pri
    iso_h[7] += vdd_hs
    iso_h[6] += gnd_hs
    iso_h[5] += vee_hs

    iso_l = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_l[1] += vcc_pri
    iso_l[2] += gnd_pri
    iso_l[7] += vdd_ls
    iso_l[6] += gnd_ls
    iso_l[5] += vee_ls

    # Driver Secondary side
    drv_h[5] += vdd_hs
    drv_h[8] += vee_hs
    drv_h[3] += gnd_hs
    
    drv_l[5] += vdd_ls
    drv_l[8] += vee_ls
    drv_l[3] += gnd_ls

    # Gate Resistors with separate turn-on/off
    def connect_gate(drv, q, vdd_sec, gnd_sec):
        r_on = R_0805(value="10")
        r_off = R_0805(value="4.7")
        d_off = D_SOD123()
        
        # Driver output to R_on and D_off
        drv[4] += r_on[1]
        drv[4] += d_off[1]
        
        # R_on to Gate
        r_on[2] += q[1]
        
        # D_off to R_off to Gate
        d_off[2] += r_off[1]
        r_off[2] += q[1]

    connect_gate(drv_h, q_h, vdd_hs, gnd_hs)
    connect_gate(drv_l, q_l, vdd_ls, gnd_ls)

    # Decoupling
    C_0805(value="100nF")[1] += vdd_hs
    C_0805(value="100nF")[2] += gnd_hs
    C_0805(value="100nF")[1] += vdd_ls
    C_0805(value="100nF")[2] += gnd_ls

# Instantiate two half-bridges
add_half_bridge(pwm_1h, pwm_1l, vsw_1, "1")
add_half_bridge(pwm_2h, pwm_2l, vsw_2, "2")

# --- Output Filter ---
l_out1 = L_PWR()
l_out1[1,2,3,4,5,6] += vsw_1
l_out1[7,8,9,10,11,12] += grid_l

l_out2 = L_PWR()
l_out2[1,2,3,4,5,6] += vsw_2
l_out2[7,8,9,10,11,12] += grid_n

# DC Link Cap
c_link = Part("test", "C_film", footprint="test:C_film")
c_link[1] += vin
c_link[2] += gnd_pri

ERC()
