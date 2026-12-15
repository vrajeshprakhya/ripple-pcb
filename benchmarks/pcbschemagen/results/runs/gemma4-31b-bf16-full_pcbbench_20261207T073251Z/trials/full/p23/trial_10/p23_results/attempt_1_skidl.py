from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vcc_pri = Net("VCC_PRI") # 12V rail for DC/DC primaries

# Control signals
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Output switch nodes
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Grid nets
grid_l = Net("GRID_L")
grid_n = Net("GRID_N")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Primary Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC # EN floating = enabled
u_buck[6] += u_buck[2] # BOOT to SW
# Feedback network for 12V (Simplified: Vout = 0.8 * (1 + R1/R2))
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="1k")
u_buck[4] += r_fb1[1]
r_fb1[2] += r_fb2[1]
r_fb2[2] += gnd_pri
u_buck[2] += vcc_pri # Simplified: SW node as output for the buck logic in this abstraction
c_buck_out = C_0805(value="10uF")
c_buck_out[1] += vcc_pri
c_buck_out[2] += gnd_pri

# --- Gate Drive Helper Function ---
def create_half_bridge_leg(pwm_h, pwm_l, switch_node, leg_id):
    # Local Grounds
    gnd_hs = Net(f"GND_HS_{leg_id}")
    gnd_ls = Net(f"GND_LS_{leg_id}")
    
    # MOSFETs
    q_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    
    q_h[2] += vin
    q_h[3] += gnd_hs
    q_h[1] += Net(f"GATE_H_{leg_id}") # Gate net
    
    q_l[2] += switch_node
    q_l[3] += gnd_pri
    q_l[1] += Net(f"GATE_L_{leg_id}") # Gate net
    
    # Gate Drivers
    u_drv_h = Part("test", "UCC21710", footprint="test:UCC21710")
    u_drv_l = Part("test", "UCC21710", footprint="test:UCC21710")
    
    # Primary side connections
    for drv, pwm in [(u_drv_h, pwm_h), (u_drv_l, pwm_l)]:
        drv[15] += vcc_pri
        drv[9] += gnd_pri
        drv[10] += pwm
        drv[11] += gnd_pri # IN- to GND
        drv[14] += vcc_pri # EN high
        drv[12] += NC
        drv[13] += NC
        drv[1] += NC
        drv[2] += NC
        drv[7] += NC
        drv[16] += NC

    # Isolated Power Supplies
    iso_h = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_l = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    
    for iso, drv, gnd_sec in [(iso_h, u_drv_h, gnd_hs), (iso_l, u_drv_l, gnd_ls)]:
        iso[1] += vcc_pri
        iso[2] += gnd_pri
        iso[7] += drv[5] # +VOUT to VDD
        iso[6] += gnd_sec # 0V to GND_SEC
        iso[5] += drv[8] # -VOUT to VEE
        drv[3] += gnd_sec # COM to GND_SEC
        
        # Decoupling
        c_vdd = C_0805(value="100nF")
        c_vdd[1] += drv[5]
        c_vdd[2] += gnd_sec
        c_vee = C_0805(value="100nF")
        c_vee[1] += drv[8]
        c_vee[2] += gnd_sec

    # Gate Resistor Network (Turn-on/off control)
    def add_gate_resistors(drv_pin, gate_net):
        r_on = R_0805(value="10")
        r_off = R_0805(value="4.7k") # Note: Using 4.7k as per E24 request, though 4.7 is typical
        d_on = D_SOD123()
        d_off = D_SOD123()
        
        # Turn-on path
        drv_pin += r_on[1]
        r_on[2] += gate_net
        d_on[1] += drv_pin
        d_on[2] += r_on[2]
        
        # Turn-off path
        drv_pin += r_off[1]
        r_off[2] += gate_net
        d_off[1] += r_off[2]
        d_off[2] += drv_pin

    add_gate_resistors(u_drv_h[4], Net(f"GATE_H_{leg_id}"))
    add_gate_resistors(u_drv_l[6], Net(f"GATE_L_{leg_id}"))
    
    # Bridge Connection
    q_h[3] += switch_node # High side source to switch node
    
# Instantiate the two legs
create_half_bridge_leg(pwm_1h, pwm_1l, vsw_1, "1")
create_half_bridge_leg(pwm_2h, pwm_2l, vsw_2, "2")

# Output filter (LCL or L) to Grid
l_out1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out1[1,2,3,4,5,6] += vsw_1
l_out1[7,8,9,10,11,12] += grid_l

l_out2 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out2[1,2,3,4,5,6] += vsw_2
l_out2[7,8,9,10,11,12] += grid_n

ERC()
