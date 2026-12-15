from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vcc_pri = Net("VCC_PRI")

# Grid Nets
grid_l = Net("GRID_L")
grid_n = Net("GRID_N")

# Switching Nodes
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# PWM Inputs
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Primary Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC # EN floating defaults to enabled
# Simple buck feedback and boot (simplified for schematic logic)
l_buck = Part("test", "L", footprint="test:L_0805", value="10uH")
u_buck[2] += l_buck[1]
l_buck[2] += vcc_pri
c_fb = C_0805(value="100nF")
u_buck[4] += c_fb[1]
c_fb[2] += gnd_pri
c_boot = C_0805(value="100nF")
u_buck[6] += c_boot[1]
c_boot[2] += u_buck[2]

# --- Inverter Bridge & Drivers ---
def create_half_bridge_leg(pwm_h, pwm_l, vsw, gnd_ref_ls, leg_id):
    # MOSFETs
    q_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    
    # High side connections
    q_h[2] += vin
    q_h[3] += vsw
    
    # Low side connections
    q_l[2] += vsw
    q_l[3] += gnd_ref_ls
    
    # Isolation Grounds
    gnd_sec_h = Net(f"GND_SEC_H_{leg_id}")
    gnd_sec_l = Net(f"GND_SEC_L_{leg_id}")
    
    # Driver High Side
    drv_h = Part("test", "UCC21710", footprint="test:UCC21710")
    drv_h[15] += vcc_pri
    drv_h[9] += gnd_pri
    drv_h[10] += pwm_h
    drv_h[11] += NC
    drv_h[14] += vcc_pri # Enable
    drv_h[3] += gnd_sec_h
    drv_h[8] += gnd_sec_h # VEE tied to GND_SEC for this config
    
    # Driver Low Side
    drv_l = Part("test", "UCC21710", footprint="test:UCC21710")
    drv_l[15] += vcc_pri
    drv_l[9] += gnd_pri
    drv_l[10] += pwm_l
    drv_l[11] += NC
    drv_l[14] += vcc_pri # Enable
    drv_l[3] += gnd_sec_l
    drv_l[8] += gnd_sec_l
    
    # Isolated Power High Side
    iso_h = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_h[1] += vcc_pri
    iso_h[2] += gnd_pri
    iso_h[7] += drv_h[5] # VDD
    iso_h[6] += gnd_sec_h
    iso_h[5] += gnd_sec_h # -VOUT to GND
    
    # Isolated Power Low Side
    iso_l = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_l[1] += vcc_pri
    iso_l[2] += gnd_pri
    iso_l[7] += drv_l[5] # VDD
    iso_l[6] += gnd_sec_l
    iso_l[5] += gnd_sec_l
    
    # Decoupling
    c_h = C_0805(value="100nF")
    c_h[1] += drv_h[5]
    c_h[2] += gnd_sec_h
    
    c_l = C_0805(value="100nF")
    c_l[1] += drv_l[5]
    c_l[2] += gnd_sec_l
    
    # Gate Drive Circuits (Separate On/Off)
    def gate_circuit(drv_pin, q_gate, gnd_sec):
        r_on = R_0805(value="10")
        r_off = R_0805(value="4.7")
        d_on = D_BAT165()
        d_off = D_BAT165()
        
        # Driver to Resistors
        drv_pin += r_on[1]
        drv_pin += r_off[1]
        
        # Resistors to Gate
        r_on[2] += q_gate
        r_off[2] += q_gate
        
        # Diodes for speed control (anti-parallel)
        d_on[1] += r_off[1] # Anode to driver
        d_on[2] += r_on[2]  # Cathode to gate
        
        d_off[1] += r_on[1]
        d_off[2] += r_off[2]
        
    gate_circuit(drv_h[4], q_h[1], gnd_sec_h)
    gate_circuit(drv_l[6], q_l[1], gnd_sec_l)
    
    # Connect MOSFET source to their respective secondary GNDs
    q_h[3] += gnd_sec_h
    q_l[3] += gnd_sec_l

# Instantiate two legs
gnd_grid = Net("GND_GRID")
create_half_bridge_leg(pwm_1h, pwm_1l, vsw_1, gnd_grid, "L1")
create_half_bridge_leg(pwm_2h, pwm_2l, vsw_2, gnd_grid, "L2")

# --- Grid Interface ---
# Leg 1 to GRID_L
l_grid1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_grid1[1,2,3,4,5,6] += vsw_1
l_grid1[7,8,9,10,11,12] += grid_l

# Leg 2 to GRID_N
l_grid2 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_grid2[1,2,3,4,5,6] += vsw_2
l_grid2[7,8,9,10,11,12] += grid_n

# Connect grid ground to bridge low-side reference
gnd_grid += grid_n

ERC()
