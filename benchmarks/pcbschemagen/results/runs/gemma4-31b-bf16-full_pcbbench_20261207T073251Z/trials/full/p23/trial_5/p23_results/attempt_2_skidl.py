from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vcc_pri = Net("VCC_PRI")

# Grid Nets
grid_l = Net("GRID_L")
grid_n = Net("GRID_N")

# PWM Inputs
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Output Switch Nodes
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Primary Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC
# Simple buck config: L and C for output
l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
c_buck = C_0805(value="100uF")
u_buck[2] += l_buck[1]
l_buck[2] += vcc_pri
c_buck[1] += vcc_pri
c_buck[2] += gnd_pri
# Feedback divider for 12V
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

# --- H-Bridge MOSFETs ---
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H") # HS1
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H") # LS1
q3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H") # HS2
q4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H") # LS2

q1[2] += vin
q1[3] += vsw_1
q2[2] += vsw_1
q2[3] += gnd_pri 
q3[2] += vin
q3[3] += vsw_2
q4[2] += vsw_2
q4[3] += gnd_pri

# --- Grid Interface Inductors ---
l_grid1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_grid1[1,2,3,4,5,6] += vsw_1
l_grid1[7,8,9,10,11,12] += grid_l

l_grid2 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_grid2[1,2,3,4,5,6] += vsw_2
l_grid2[7,8,9,10,11,12] += grid_n

# --- Gate Driver Logic ---
def create_gate_drive(pwm_net, mosfet, domain_name):
    gnd_sec = Net(domain_name)
    vdd_sec = Net(domain_name + "_VDD")
    vee_sec = Net(domain_name + "_VEE")
    
    # Isolated DC/DC
    iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso[1] += vcc_pri
    iso[2] += gnd_pri
    iso[7] += vdd_sec
    iso[6] += gnd_sec
    iso[5] += vee_sec
    
    # Driver
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vcc_pri
    drv[9] += gnd_pri
    drv[14] += vcc_pri # Enable
    drv[10] += pwm_net
    drv[11] += gnd_pri
    drv[5] += vdd_sec
    drv[8] += vee_sec
    drv[3] += gnd_sec
    
    # Decoupling
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_sec
    c_dec[2] += gnd_sec
    
    # Gate Resistor Network (Turn-on/off separation)
    r_on = R_0805(value="10k")
    r_off = R_0805(value="4.7k")
    d_on = D_SOD123()
    d_off = D_SOD123()
    
    # Driver Output (OUTH) to Resistors and Diodes
    drv[4] += r_on[1]
    drv[4] += d_on[1] # Anode to driver, Cathode to gate (for off)
    drv[4] += r_off[1]
    drv[4] += d_off[1]
    
    # Resistors to Gate
    r_on[2] += mosfet[1]
    r_off[2] += mosfet[1]
    
    # Diodes for speed control
    d_on[2] += mosfet[1]
    d_off[2] += drv[4]
    
    # MOSFET Source to domain GND
    mosfet[3] += gnd_sec
    
    # Explicitly mark all unused pins as NC to satisfy ERC
    drv[1] += NC   # AIN
    drv[2] += NC   # OC
    drv[6] += NC   # OUTL
    drv[7] += NC   # CLMPI
    drv[12] += NC  # RDY
    drv[13] += NC  # FLT
    drv[16] += NC  # APWM

# Instantiate drivers for each MOSFET
create_gate_drive(pwm_1h, q1, "GND_HS1")
create_gate_drive(pwm_1l, q2, "GND_LS1")
create_gate_drive(pwm_2h, q3, "GND_HS2")
create_gate_drive(pwm_2l, q4, "GND_LS2")

ERC()
