from skidl import *

# --- Nets ---
# Primary Side
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_12v = Net("VDD_12V")

# Control Inputs
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Power Outputs
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")
grid_l = Net("GRID_L")
grid_n = Net("GRID_N")

# Secondary Side Grounds (Isolated)
gnd_hs1 = Net("GND_HS1")
gnd_ls1 = Net("GND_LS1")
gnd_hs2 = Net("GND_HS2")
gnd_ls2 = Net("GND_LS2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Primary Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC # EN floating
u_buck[6] += u_buck[2] # Boot strap
# Feedback loop for 12V (Simplified: R divider)
rfb = R_0805(value="10k")
rb = R_0805(value="1k")
vdd_12v += rfb[1]
rfb[2] += u_buck[4]
u_buck[4] += rb[1]
rb[2] += gnd_pri
# Buck output inductor and cap
l_buck = Part("test", "L", footprint="test:L_0805", value="4.7uH")
u_buck[2] += l_buck[1]
l_buck[2] += vdd_12v
c_buck = C_0805(value="100uF")
c_buck[1] += vdd_12v
c_buck[2] += gnd_pri

# --- Half-Bridge Implementation Function ---
def add_half_bridge(pwm_h, pwm_l, vsw, gnd_hs, gnd_ls, id_suffix):
    # MOSFETs
    q_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    
    q_h[2] += vin      # Drain to DC+
    q_h[3] += vsw      # Source to Switch node
    q_l[2] += vsw      # Drain to Switch node
    q_l[3] += gnd_pri  # Low side source to GND_PRI (simplified for this topology)
    # Note: In a true isolated H-bridge, low side source is usually a separate rail
    # but here we treat the low side return as the primary ground reference for the bridge.
    
    # Isolated DC/DC for High Side
    iso_h = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_h[1] += vdd_12v
    iso_h[2] += gnd_pri
    vdd_h = Net(f"VDD_H_{id_suffix}")
    vee_h = Net(f"VEE_H_{id_suffix}")
    iso_h[7] += vdd_h
    iso_h[6] += gnd_hs
    iso_h[5] += vee_h
    
    # Isolated DC/DC for Low Side
    iso_l = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_l[1] += vdd_12v
    iso_l[2] += gnd_pri
    vdd_l = Net(f"VDD_L_{id_suffix}")
    vee_l = Net(f"VEE_L_{id_suffix}")
    iso_l[7] += vdd_l
    iso_l[6] += gnd_ls
    iso_l[5] += vee_l

    # Drivers
    drv_h = Part("test", "UCC21710", footprint="test:UCC21710")
    drv_l = Part("test", "UCC21710", footprint="test:UCC21710")
    
    # Driver H connections
    drv_h[15] += vdd_12v
    drv_h[9] += gnd_pri
    drv_h[10] += pwm_h
    drv_h[11] += NC
    drv_h[14] += vdd_12v # Enable
    drv_h[5] += vdd_h
    drv_h[8] += vee_h
    drv_h[3] += gnd_hs
    
    # Driver L connections
    drv_l[15] += vdd_12v
    drv_l[9] += gnd_pri
    drv_l[10] += pwm_l
    drv_l[11] += NC
    drv_l[14] += vdd_12v # Enable
    drv_l[5] += vdd_l
    drv_l[8] += vee_l
    drv_l[3] += gnd_ls

    # Decoupling
    c_h = C_0805(value="100nF")
    c_h[1] += vdd_h; c_h[2] += gnd_hs
    c_l = C_0805(value="100nF")
    c_l[1] += vdd_l; c_l[2] += gnd_ls

    # Gate Drive with separate On/Off resistors
    def create_gate_drive(drv_pin, mos_gate):
        r_on = R_0805(value="10")
        r_off = R_0805(value="4.7")
        d_on = D_BAT165()
        d_off = D_BAT165()
        
        drv_pin += r_on[1]
        drv_pin += r_off[1]
        
        r_on[2] += mos_gate
        r_off[2] += mos_gate
        
        d_on[1] += drv_pin
        d_on[2] += r_on[2]
        
        d_off[1] += r_off[2]
        d_off[2] += drv_pin

    create_gate_drive(drv_h[4], q_h[1])
    create_gate_drive(drv_l[6], q_l[1])

# Instantiate two half-bridges
add_half_bridge(pwm_1h, pwm_1l, vsw_1, gnd_hs1, gnd_ls1, "1")
add_half_bridge(pwm_2h, pwm_2l, vsw_2, gnd_hs2, gnd_ls2, "2")

# --- Output Filter ---
l_out1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out1[1,2,3,4,5,6] += vsw_1
l_out1[7,8,9,10,11,12] += grid_l

l_out2 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out2[1,2,3,4,5,6] += vsw_2
l_out2[7,8,9,10,11,12] += grid_n

ERC()
