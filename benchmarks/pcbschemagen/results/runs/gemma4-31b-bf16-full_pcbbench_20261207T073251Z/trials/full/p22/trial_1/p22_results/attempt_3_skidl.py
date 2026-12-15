from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vcc_pri = Net("VCC_PRI")

# Phase outputs
vsw1 = Net("VSW_1")
vsw2 = Net("VSW_2")
vsw3 = Net("VSW_3")

# Input PWMs
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")
pwm_3h = Net("PWM_3_H")
pwm_3l = Net("PWM_3_L")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Primary Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri

# Fix: Decoupling on buck_vin
c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

# Fix: Use unique nets for NC to avoid role conflicts
u_buck[5] += Net(f"NC_BUCK_EN") 
u_buck[6] += Net(f"NC_BUCK_BOOT")

l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
c_buck = C_0805(value="100uF")
u_buck[2] += l_buck[1]
l_buck[2] += vcc_pri
c_buck[1] += vcc_pri
c_buck[2] += gnd_pri

r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="2.2k")
vcc_pri += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

# --- Half-Bridge Generator ---
def create_half_bridge(phase_idx, pwm_h, pwm_l, vsw_net):
    # Isolation domains for this phase
    gnd_sec = Net(f"GND_SEC_{phase_idx}")
    vdd_sec = Net(f"VDD_SEC_{phase_idx}")
    vee_sec = Net(f"VEE_SEC_{phase_idx}")

    # Isolated DC/DC
    iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_pwr[1] += vcc_pri
    iso_pwr[2] += gnd_pri
    iso_pwr[7] += vdd_sec
    iso_pwr[6] += gnd_sec
    iso_pwr[5] += vee_sec

    # Gate Driver
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vcc_pri
    drv[9] += gnd_pri
    drv[5] += vdd_sec
    drv[8] += vee_sec
    drv[3] += gnd_pri # COM
    drv[14] += vcc_pri # Reset/Enable high
    
    # Inputs
    drv[10] += pwm_h
    drv[11] += pwm_l 
    
    # Fix: Unique NC nets for each driver instance to avoid role conflicts
    drv[1] += Net(f"NC_DRV{phase_idx}_AIN")
    drv[2] += Net(f"NC_DRV{phase_idx}_OC")
    drv[12] += Net(f"NC_DRV{phase_idx}_RDY")
    drv[13] += Net(f"NC_DRV{phase_idx}_FLT")
    drv[7] += Net(f"NC_DRV{phase_idx}_CLMPI")
    drv[16] += Net(f"NC_DRV{phase_idx}_APWM")

    # MOSFETs
    q_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    
    q_h[2] += vin
    q_h[3] += vsw_net
    q_l[2] += vsw_net
    q_l[3] += gnd_sec

    # Gate Drive Networks (Separate On/Off)
    def gate_network(drv_pin, mos_gate):
        r_on = R_0805(value="10")
        r_off = R_0805(value="47")
        d_on = D_BAT165()
        d_off = D_BAT165()
        
        drv_pin += r_on[1]
        drv_pin += d_off[1]
        
        r_on[2] += mos_gate
        r_on[2] += d_on[1]
        
        d_off[2] += r_off[1]
        r_off[2] += mos_gate
        r_off[2] += d_on[2]
        
    gate_network(drv[4], q_h[1]) # High side
    gate_network(drv[6], q_l[1]) # Low side

    # Decoupling for driver supply
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_sec
    c_dec[2] += gnd_sec

# Instantiate 3 phases
create_half_bridge(1, pwm_1h, pwm_1l, vsw1)
create_half_bridge(2, pwm_2h, pwm_2l, vsw2)
create_half_bridge(3, pwm_3h, pwm_3l, vsw3)

ERC()
