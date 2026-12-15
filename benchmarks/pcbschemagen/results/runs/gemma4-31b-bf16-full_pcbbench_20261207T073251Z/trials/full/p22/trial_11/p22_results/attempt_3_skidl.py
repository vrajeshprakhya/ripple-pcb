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
pwm_3h = Net("PWM_3_H")
pwm_3l = Net("PWM_3_L")

# Phase Outputs
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")
vsw_3 = Net("VSW_3")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Primary Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri

# FIX: Add missing decoupling on buck_vin (pin 3)
c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

# Buck implementation
l_buck = L_0805(value="10uH")
c_buck = C_0805(value="100uF")
u_buck[2] += l_buck[1]
l_buck[2] += vcc_pri
vcc_pri += c_buck[1]
c_buck[2] += gnd_pri

# Feedback divider for 12V
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vcc_pri += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

# Boot strap
c_boot = C_0805(value="100nF")
u_buck[6] += c_boot[1]
c_boot[2] += u_buck[2]

# Primary decoupling
c_dec_pri = C_0805(value="100nF")
c_dec_pri[1] += vcc_pri
c_dec_pri[2] += gnd_pri

# FIX: Avoid global NC for pins with different roles to prevent role conflicts
u_buck[5] += Net("NC_BUCK_EN")

# --- Half-Bridge Generator ---
def create_half_bridge(phase_num, pwm_h, pwm_l, vsw_net):
    # Domain nets
    gnd_sec = Net(f"GND_PH{phase_num}")
    vdd_sec = Net(f"VDD_PH{phase_num}")
    vee_sec = Net(f"VEE_PH{phase_num}")

    # Isolated DC/DC
    iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso[1] += vcc_pri
    iso[2] += gnd_pri
    iso[7] += vdd_sec
    iso[6] += gnd_sec
    iso[5] += vee_sec

    # Gate Driver
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vcc_pri
    drv[9] += gnd_pri
    drv[5] += vdd_sec
    drv[8] += vee_sec
    drv[3] += gnd_pri
    drv[14] += vcc_pri # Enable high
    drv[10] += pwm_h
    drv[11] += pwm_l
    
    # FIX: Use unique nets for unused pins to avoid role conflict
    drv[1] += Net(f"NC_DRV{phase_num}_AIN")
    drv[2] += Net(f"NC_DRV{phase_num}_OC")
    drv[7] += Net(f"NC_DRV{phase_num}_CLMPI")
    drv[12] += Net(f"NC_DRV{phase_num}_RDY")
    drv[13] += Net(f"NC_DRV{phase_num}_FLT")
    drv[16] += Net(f"NC_DRV{phase_num}_APWM")
    
    # Decoupling for Driver
    cd_sec = C_0805(value="100nF")
    cd_sec[1] += vdd_sec
    cd_sec[2] += gnd_sec

    # MOSFETs
    q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    
    q_hs[2] += vin
    q_hs[3] += vsw_net
    q_ls[2] += vsw_net
    q_ls[3] += gnd_sec

    # Gate Resistor Networks (On/Off separate)
    def gate_network(drv_pin, mos_gate_pin):
        r_on = R_0805(value="10")
        r_off = R_0805(value="4.7")
        d_on = D_BAT165()
        d_off = D_BAT165()
        
        # Turn-on path: Driver -> R_on -> Gate
        drv_pin += r_on[1]
        r_on[2] += mos_gate_pin
        # Turn-off path: Driver -> R_off -> Gate
        drv_pin += r_off[1]
        r_off[2] += mos_gate_pin
        # Diodes to steer current
        d_on[1] += r_on[2]
        d_on[2] += drv_pin
        d_off[1] += r_off[2]
        d_off[2] += drv_pin

    gate_network(drv[4], q_hs[1]) # High side
    gate_network(drv[6], q_ls[1]) # Low side

# Instantiate 3 phases
create_half_bridge(1, pwm_1h, pwm_1l, vsw_1)
create_half_bridge(2, pwm_2h, pwm_2l, vsw_2)
create_half_bridge(3, pwm_3h, pwm_3l, vsw_3)

ERC()
