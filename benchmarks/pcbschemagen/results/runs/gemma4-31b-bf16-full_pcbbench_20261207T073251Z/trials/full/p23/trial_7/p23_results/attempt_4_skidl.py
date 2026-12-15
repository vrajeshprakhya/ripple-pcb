from skidl import *

# Nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_pri = Net("VDD_PRI")

# PWM Inputs
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Power Outputs
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")
grid_l = Net("GRID_L")
grid_n = Net("GRID_N")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Primary Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri

# Decoupling for buck_vin
c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

# Bootstrap circuit: BOOT -> C_boot -> SW
c_boot = C_0805(value="100nF")
u_buck[6] += c_boot[1]
c_boot[2] += u_buck[2]

# Enable pin to unique net to avoid role conflict with other NC pins
net_en = Net("BUCK_EN")
u_buck[5] += net_en

l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
u_buck[2] += l_buck[1]
l_buck[2] += vdd_pri

c_out_buck = C_0805(value="10uF")
c_out_buck[1] += vdd_pri
c_out_buck[2] += gnd_pri

# Feedback divider for 12V
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vdd_pri += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

# --- Bridge Implementation ---
def create_half_bridge_leg(pwm_h, pwm_l, vsw, v_dc_pos, v_dc_neg, leg_id):
    # Nets for this leg
    gnd_h = Net(f"GND_HS_{leg_id}")
    gnd_l = Net(f"GND_LS_{leg_id}")
    vdd_h = Net(f"VDD_HS_{leg_id}")
    vdd_l = Net(f"VDD_LS_{leg_id}")
    
    # MOSFETs
    q_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    
    q_h[2] += v_dc_pos
    q_h[3] += vsw
    q_l[2] += vsw
    q_l[3] += v_dc_neg
    
    # Drivers
    drv_h = Part("test", "UCC21710", footprint="test:UCC21710")
    drv_l = Part("test", "UCC21710", footprint="test:UCC21710")
    
    # Primary side connections
    drv_h[15] += vdd_pri
    drv_h[9] += gnd_pri
    drv_h[10] += pwm_h
    drv_h[11] += Net(f"NC_H_{leg_id}_11")
    drv_h[14] += vdd_pri # Enable
    
    drv_l[15] += vdd_pri
    drv_l[9] += gnd_pri
    drv_l[10] += pwm_l
    drv_l[11] += Net(f"NC_L_{leg_id}_11")
    drv_l[14] += vdd_pri # Enable
    
    # Mark unused pins as unique nets to satisfy ERC role checks
    for i, drv in enumerate([drv_h, drv_l]):
        prefix = "H" if i==0 else "L"
        drv[1] += Net(f"NC_{prefix}_{leg_id}_1")
        drv[2] += Net(f"NC_{prefix}_{leg_id}_2")
        drv[6] += Net(f"NC_{prefix}_{leg_id}_6")
        drv[7] += Net(f"NC_{prefix}_{leg_id}_7")
        drv[12] += Net(f"NC_{prefix}_{leg_id}_12")
        drv[13] += Net(f"NC_{prefix}_{leg_id}_13")
        drv[16] += Net(f"NC_{prefix}_{leg_id}_16")
    
    # Secondary side power
    iso_h = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_h[1] += vdd_pri
    iso_h[2] += gnd_pri
    iso_h[7] += vdd_h
    iso_h[6] += gnd_h
    iso_h[5] += gnd_h
    
    iso_l = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_l[1] += vdd_pri
    iso_l[2] += gnd_pri
    iso_l[7] += vdd_l
    iso_l[6] += gnd_l
    iso_l[5] += gnd_l
    
    # Driver Power and Decoupling
    drv_h[5] += vdd_h
    drv_h[8] += gnd_h
    drv_h[3] += gnd_h
    c_dec_h = C_0805(value="100nF")
    c_dec_h[1] += vdd_h
    c_dec_h[2] += gnd_h
    
    drv_l[5] += vdd_l
    drv_l[8] += gnd_l
    drv_l[3] += gnd_l
    c_dec_l = C_0805(value="100nF")
    c_dec_l[1] += vdd_l
    c_dec_l[2] += gnd_l
    
    # Gate Drive with separate On/Off resistors
    def connect_gate(drv_pin, mos_gate):
        r_on = R_0805(value="10")
        r_off = R_0805(value="47")
        d_on = D_BAT165()
        d_off = D_BAT165()
        
        drv_pin += r_on[1]
        drv_pin += r_off[1]
        
        r_on[2] += mos_gate
        d_off[1] += r_on[1]
        d_off[2] += r_on[2]
        
        r_off[2] += mos_gate
        d_on[1] += r_off[2]
        d_on[2] += r_off[1]

    connect_gate(drv_h[4], q_h[1])
    connect_gate(drv_l[4], q_l[1])
    
    # Tie driver secondary ground to MOSFET source
    drv_h[8] += q_h[3]
    drv_l[8] += q_l[3]

# Instantiate two legs for H-bridge
create_half_bridge_leg(pwm_1h, pwm_1l, vsw_1, vin, grid_n, "1")
create_half_bridge_leg(pwm_2h, pwm_2l, vsw_2, vin, grid_n, "2")

# Output Filter
l_out1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
vsw_1 += l_out1[1,2,3,4,5,6]
l_out1[7,8,9,10,11,12] += grid_l

l_out2 = Part("test", "Inductor_power", footprint="test:Inductor_power")
vsw_2 += l_out2[1,2,3,4,5,6]
l_out2[7,8,9,10,11,12] += grid_l

ERC()
