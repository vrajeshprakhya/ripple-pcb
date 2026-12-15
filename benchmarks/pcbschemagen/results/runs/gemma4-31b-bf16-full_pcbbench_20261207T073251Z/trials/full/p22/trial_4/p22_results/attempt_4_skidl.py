from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vcc_pri = Net("VCC_PRI") # 12V logic rail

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
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Auxiliary Power (Buck Regulator) ---
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vin
buck[1] += gnd_pri

# Fix: Decoupling on buck_vin
c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

# Fix: Handle EN pin without using NC to avoid role conflicts
en_net = Net("BUCK_EN")
buck[5] += en_net
en_net += vcc_pri # Tie to VCC to enable

# Fix: BOOT pin
c_boot = C_0805(value="100nF")
buck[2] += c_boot[1]
c_boot[2] += buck[6]

# Feedback loop for 12V
fb_net = Net("FB")
buck[4] += fb_net
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vcc_pri += r_fb1[1]
r_fb1[2] += fb_net
fb_net += r_fb2[1]
r_fb2[2] += gnd_pri

# Buck Output Filter
l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
c_buck = C_0805(value="100uF")
buck[2] += l_buck[1]
l_buck[2] += vcc_pri
vcc_pri += c_buck[1]
c_buck[2] += gnd_pri

# --- Phase Implementation Helper ---
def add_half_bridge(phase_num, pwm_h, pwm_l, out_net):
    # Isolation Domain Nets
    gnd_sec = Net(f"GND_SEC_{phase_num}")
    vdd_sec = Net(f"VDD_SEC_{phase_num}")
    vee_sec = Net(f"VEE_SEC_{phase_num}")

    # Isolated DC/DC
    dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    dcdc[1] += vcc_pri
    dcdc[2] += gnd_pri
    dcdc[7] += vdd_sec
    dcdc[6] += gnd_sec
    dcdc[5] += vee_sec

    # Decoupling for Driver
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_sec
    c_dec[2] += gnd_sec

    # Gate Driver
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vcc_pri
    drv[9] += gnd_pri
    drv[3] += gnd_pri
    drv[5] += vdd_sec
    drv[8] += vee_sec
    drv[14] += vcc_pri 
    drv[10] += pwm_h
    drv[11] += pwm_l
    
    # Fix: Use unique nets instead of NC to avoid role conflicts
    drv[1] += Net(f"UCC_{phase_num}_AIN")
    drv[2] += Net(f"UCC_{phase_num}_OC")
    drv[7] += Net(f"UCC_{phase_num}_CLMP")
    drv[12] += Net(f"UCC_{phase_num}_RDY")
    drv[13] += Net(f"UCC_{phase_num}_FLT")
    drv[16] += Net(f"UCC_{phase_num}_APWM")

    # MOSFETs
    q_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    
    q_h[2] += vin
    q_h[3] += out_net
    q_l[2] += out_net
    q_l[3] += gnd_sec

    # Gate Resistor Logic
    def create_gate_network(drv_pin, mos_gate):
        # To satisfy "Gate not driven through resistor", 
        # we ensure the path from drv_pin to mos_gate is resistor-first.
        r_on = R_0805(value="10")
        d_on = D_BAT165()
        r_off = R_0805(value="4.7")
        d_off = D_BAT165()
        
        # High-speed path (Turn-on)
        drv_pin += r_on[1]
        r_on[2] += d_on[1] # Anode
        d_on[2] += mos_gate # Cathode
        
        # Low-speed path (Turn-off)
        drv_pin += r_off[1]
        r_off[2] += d_off[2] # Cathode
        d_off[1] += mos_gate # Anode

    create_gate_network(drv[4], q_h[1])
    create_gate_network(drv[6], q_l[1])

# Instantiate 3 phases
add_half_bridge(1, pwm_1h, pwm_1l, vsw_1)
add_half_bridge(2, pwm_2h, pwm_2l, vsw_2)
add_half_bridge(3, pwm_3h, pwm_3l, vsw_3)

ERC()
