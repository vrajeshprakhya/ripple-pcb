from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vcc_pri = Net("VCC_PRI")

grid_l = Net("GRID_L")
grid_n = Net("GRID_N")

vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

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
u_buck[5] += NC 
l_buck = Part("test", "L", footprint="test:L_0805", value="10uH")
u_buck[2] += l_buck[1]
l_buck[2] += vcc_pri
c_fb = C_0805(value="100nF")
c_fb[1] += u_buck[4]
c_fb[2] += gnd_pri
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += u_buck[2]

# --- Inverter Bridge & Drivers ---
def create_half_bridge_leg(pwm_h, pwm_l, vsw, leg_id):
    # MOSFETs
    q_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    
    q_h[2] += vin
    q_h[3] += vsw
    
    gnd_sec_h = Net(f"GND_SEC_H_{leg_id}")
    gnd_sec_l = Net(f"GND_SEC_L_{leg_id}")
    
    q_l[2] += vsw
    q_l[3] += gnd_sec_l
    
    # Driver High Side
    drv_h = Part("test", "UCC21710", footprint="test:UCC21710")
    drv_h[1] += NC # AIN
    drv_h[2] += NC # OC
    drv_h[3] += gnd_sec_h # COM
    drv_h[5] += Net(f"VDD_H_{leg_id}") # VDD
    drv_h[6] += NC # OUTL
    drv_h[7] += NC # CLMPI
    drv_h[8] += gnd_sec_h # VEE
    drv_h[9] += gnd_pri # GND
    drv_h[10] += pwm_h # IN+
    drv_h[11] += NC # IN-
    drv_h[12] += NC # RDY
    drv_h[13] += NC # FLT
    drv_h[14] += vcc_pri # EN
    drv_h[15] += vcc_pri # VCC
    drv_h[16] += NC # APWM
    
    # Driver Low Side
    drv_l = Part("test", "UCC21710", footprint="test:UCC21710")
    drv_l[1] += NC # AIN
    drv_l[2] += NC # OC
    drv_l[3] += gnd_sec_l # COM
    drv_l[4] += NC # OUTH
    drv_l[5] += Net(f"VDD_L_{leg_id}") # VDD
    drv_l[6] += Net(f"GATE_L_{leg_id}") # OUTL
    drv_l[7] += NC # CLMPI
    drv_l[8] += gnd_sec_l # VEE
    drv_l[9] += gnd_pri # GND
    drv_l[10] += pwm_l # IN+
    drv_l[11] += NC # IN-
    drv_l[12] += NC # RDY
    drv_l[13] += NC # FLT
    drv_l[14] += vcc_pri # EN
    drv_l[15] += vcc_pri # VCC
    drv_l[16] += NC # APWM
    
    # Isolated Power High Side
    iso_h = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_h[1] += vcc_pri
    iso_h[2] += gnd_pri
    iso_h[7] += drv_h[5]
    iso_h[6] += gnd_sec_h
    iso_h[5] += gnd_sec_h
    
    # Isolated Power Low Side
    iso_l = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_l[1] += vcc_pri
    iso_l[2] += gnd_pri
    iso_l[7] += drv_l[5]
    iso_l[6] += gnd_sec_l
    iso_l[5] += gnd_sec_l
    
    # Decoupling
    ch = C_0805(value="100nF")
    ch[1] += drv_h[5]
    ch[2] += gnd_sec_h
    
    cl = C_0805(value="100nF")
    cl[1] += drv_l[5]
    cl[2] += gnd_sec_l
    
    # Gate Drive Circuits (Separate On/Off)
    def gate_circuit(drv_out_pin, q_gate):
        r_on = R_0805(value="10")
        r_off = R_0805(value="4.7")
        d_on = D_BAT165()
        d_off = D_BAT165()
        drv_out_pin += r_on[1]
        drv_out_pin += r_off[1]
        r_on[2] += q_gate
        r_off[2] += q_gate
        d_on[1] += r_off[1]
        d_on[2] += r_on[2]
        d_off[1] += r_on[1]
        d_off[2] += r_off[2]
        
    gate_circuit(drv_h[4], q_h[1])
    gate_circuit(drv_l[6], q_l[1])
    
    q_h[3] += gnd_sec_h

# Instantiate legs
create_half_bridge_leg(pwm_1h, pwm_1l, vsw_1, "L1")
create_half_bridge_leg(pwm_2h, pwm_2l, vsw_2, "L2")

# --- Grid Interface ---
l_grid1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_grid1[1,2,3,4,5,6] += vsw_1
l_grid1[7,8,9,10,11,12] += grid_l

l_grid2 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_grid2[1,2,3,4,5,6] += vsw_2
l_grid2[7,8,9,10,11,12] += grid_n

# Reference ground for the grid
grid_n += Net("GND_SEC_L_L2")

ERC()
