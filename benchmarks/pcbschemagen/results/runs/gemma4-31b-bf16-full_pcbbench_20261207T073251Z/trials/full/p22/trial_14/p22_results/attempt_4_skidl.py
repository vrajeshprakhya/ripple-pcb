from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_pri = Net("VDD_PRI") # 12V from Buck

# PWM Inputs
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")
pwm_3h = Net("PWM_3_H")
pwm_3l = Net("PWM_3_L")

# Phase Outputs
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")
vsw_3 = Net("VSW_3")

# Unique NC nets to avoid role conflicts
nc_buck = Net("NC_BUCK")
nc_sense = Net("NC_SENSE")
nc_logic = Net("NC_LOGIC")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Primary Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += nc_buck # Tie EN to NC

# Decoupling on buck_vin
c_vin_dec = C_0805(value="10uF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

u_buck[2] += Net("BUCK_SW")
l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
l_buck[1] += Net("BUCK_SW")
l_buck[2] += vdd_pri
c_out_buck = C_0805(value="100uF")
c_out_buck[1] += vdd_pri
c_out_buck[2] += gnd_pri
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
r_fb1[1] += vdd_pri
r_fb1[2] += u_buck[4]
r_fb2[1] += u_buck[4]
r_fb2[2] += gnd_pri
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += Net("BUCK_SW")

# --- Half-Bridge Construction Function ---
def add_half_bridge(phase_num, pwm_h, pwm_l, out_net):
    gnd_sec = Net(f"GND_PH{phase_num}")
    vdd_sec = Net(f"VDD_PH{phase_num}")
    vee_sec = Net(f"VEE_PH{phase_num}")
    
    # Isolated DC/DC
    iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso[1] += vdd_pri
    iso[2] += gnd_pri
    iso[7] += vdd_sec
    iso[6] += gnd_sec
    iso[5] += vee_sec
    
    # Gate Driver
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vdd_pri
    drv[9] += gnd_pri
    drv[10] += pwm_h
    drv[11] += pwm_l
    drv[14] += vdd_pri # Enable high
    drv[5] += vdd_sec
    drv[8] += vee_sec
    drv[3] += gnd_sec
    
    # Tie unused pins to specific NC nets to avoid role conflicts
    drv[1] += nc_sense # AIN
    drv[2] += nc_sense # OC
    drv[7] += nc_sense # CLMPI
    drv[12] += nc_logic # RDY
    drv[13] += nc_logic # FLT
    drv[16] += nc_logic # APWM
    
    # Decoupling
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_sec
    c_dec[2] += gnd_sec
    
    # MOSFETs
    q_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    
    q_h[2] += vin
    q_h[3] += out_net
    q_l[2] += out_net
    q_l[3] += gnd_sec
    
    # Gate Resistor Networks (Separate Turn-on/off)
    def add_gate_network(drv_pin, q_gate):
        r_on = R_0805(value="10")
        d_on = D_BAT165()
        r_off = R_0805(value="4.7")
        d_off = D_BAT165()
        
        drv_pin += r_on[1]
        drv_pin += d_off[1] 
        
        r_on[2] += q_gate
        r_on[2] += d_on[1] 
        
        d_off[2] += r_off[1]
        r_off[2] += q_gate
        r_off[2] += d_on[2] 
        
    add_gate_network(drv[4], q_h[1])
    add_gate_network(drv[6], q_l[1])

# Instantiate 3 Phases
add_half_bridge(1, pwm_1h, pwm_1l, vsw_1)
add_half_bridge(2, pwm_2h, pwm_2l, vsw_2)
add_half_bridge(3, pwm_3h, pwm_3l, vsw_3)

ERC()
