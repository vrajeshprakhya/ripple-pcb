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
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Power Supply: Primary Buck ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += Net("NC_BUCK_EN") # Unique NC net for buck_en role

# Input Decoupling for Buck
c_vin_dec = C_0805(value="10uF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
c_buck_out = C_0805(value="100uF")
u_buck[2] += l_buck[1]
l_buck[2] += vcc_pri
c_buck_out[1] += vcc_pri
c_buck_out[2] += gnd_pri

r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vcc_pri += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

c_boot = C_0805(value="100nF")
u_buck[6] += c_boot[1]
c_boot[2] += u_buck[2]

# --- MOSFETs and Drivers Helper Function ---
def create_half_bridge_leg(pwm_h, pwm_l, vsw_node, leg_id):
    gnd_hs = Net(f"GND_HS_{leg_id}")
    gnd_ls = Net(f"GND_LS_{leg_id}")
    
    q_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    
    q_h[2] += vin
    q_h[3] += vsw_node
    q_l[2] += vsw_node
    q_l[3] += gnd_ls
    
    u_drv_h = Part("test", "UCC21710", footprint="test:UCC21710")
    u_drv_l = Part("test", "UCC21710", footprint="test:UCC21710")
    
    for drv in [u_drv_h, u_drv_l]:
        drv[15] += vcc_pri
        drv[9] += gnd_pri
        drv[14] += vcc_pri 
        c_dec = C_0805(value="100nF")
        drv[15] += c_dec[1]
        c_dec[2] += gnd_pri

    u_drv_h[10] += pwm_h
    u_drv_l[10] += pwm_l
    
    def add_iso_power(drv, gnd_sec):
        iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
        iso[1] += vcc_pri
        iso[2] += gnd_pri
        iso[7] += drv[5] 
        iso[6] += gnd_sec 
        iso[5] += drv[8] 
        c_vdd = C_0805(value="100nF")
        drv[5] += c_vdd[1]
        c_vdd[2] += gnd_sec
        
    add_iso_power(u_drv_h, gnd_hs)
    add_iso_power(u_drv_l, gnd_ls)
    
    u_drv_h[3] += gnd_hs
    u_drv_l[3] += gnd_ls

    def connect_gate(drv, q):
        r_on = R_0805(value="10")
        r_off = R_0805(value="4.7")
        d_off = D_SOD123()
        drv[4] += r_on[1]
        drv[4] += d_off[1] 
        d_off[2] += r_off[1]
        r_on[2] += q[1]
        r_off[2] += q[1]
        drv[6] += Net("NC_OUTL")

    connect_gate(u_drv_h, q_h)
    connect_gate(u_drv_l, q_l)
    
    for drv in [u_drv_h, u_drv_l]:
        drv[1] += Net("NC_SENSE_PLUS")
        drv[2] += Net("NC_SENSE_MINUS_1")
        drv[7] += Net("NC_SENSE_MINUS_2")
        drv[11] += Net("NC_LOGIC_IN")
        drv[12] += Net("NC_LOGIC_OUT_1")
        drv[13] += Net("NC_LOGIC_OUT_2")
        drv[16] += Net("NC_LOGIC_IN_2")

create_half_bridge_leg(pwm_1h, pwm_1l, vsw_1, "1")
create_half_bridge_leg(pwm_2h, pwm_2l, vsw_2, "2")

# Output Filter
l_out1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
for p in range(1, 7): l_out1[p] += vsw_1
for p in range(7, 13): l_out1[p] += grid_l

l_out2 = Part("test", "Inductor_power", footprint="test:Inductor_power")
for p in range(1, 7): l_out2[p] += vsw_2
for p in range(7, 13): l_out2[p] += grid_n

ERC()
