from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vcc_pri = Net("VCC_PRI")
fb_net = Net("FB_NET")

# Input signals
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")
pwm_3h = Net("PWM_3_H")
pwm_3l = Net("PWM_3_L")

# Output signals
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

# Fix: Input decoupling for buck_vin
c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

# Fix: Avoid NC role conflicts by using unique nets for unused pins
u_buck[5] += Net("BUCK_EN_NC") 

# Buck Filter
l_buck = L_0805(value="4.7uH")
c_buck = C_0805(value="100uF")
u_buck[2] += l_buck[1]
l_buck[2] += vcc_pri
l_buck[2] += c_buck[1]
c_buck[2] += gnd_pri

# Fix: Feedback resistor divider to resolve role conflict (buck_fb vs supply_vdd)
r_fb_top = R_0805(value="100k")
r_fb_bot = R_0805(value="10k")
vcc_pri += r_fb_top[1]
r_fb_top[2] += fb_net
fb_net += u_buck[4]
fb_net += r_fb_bot[1]
r_fb_bot[2] += gnd_pri

# Bootstrap capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += u_buck[2]

# --- Phase Implementation Function ---
def add_half_bridge(phase_num, pwm_h, pwm_l, vsw_net, gnd_sec_name):
    gnd_sec = Net(gnd_sec_name)
    vdd_sec = Net(f"VDD_SEC_{phase_num}")
    vee_sec = Net(f"VEE_SEC_{phase_num}")

    # Isolated DC/DC
    dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    dcdc[1] += vcc_pri
    dcdc[2] += gnd_pri
    dcdc[7] += vdd_sec
    dcdc[6] += gnd_sec
    dcdc[5] += vee_sec

    # Driver
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vcc_pri
    drv[9] += gnd_pri
    drv[3] += gnd_pri
    drv[5] += vdd_sec
    drv[8] += vee_sec
    drv[14] += vcc_pri # Enable
    drv[10] += pwm_h
    drv[11] += pwm_l
    
    # Fix: Unique nets for unused pins to avoid role conflicts
    drv[1] += Net(f"DRV{phase_num}_AIN_NC")
    drv[2] += Net(f"DRV{phase_num}_OC_NC")
    drv[7] += Net(f"DRV{phase_num}_CLMP_NC")
    drv[12] += Net(f"DRV{phase_num}_RDY_NC")
    drv[13] += Net(f"DRV{phase_num}_FLT_NC")
    drv[16] += Net(f"DRV{phase_num}_APWM_NC")

    # Decoupling
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_sec
    c_dec[2] += gnd_sec

    # MOSFETs
    q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    
    q_hs[2] += vin
    q_hs[3] += vsw_net
    q_ls[2] += vsw_net
    q_ls[3] += gnd_sec

    # Gate Drive Networks
    def create_gate_net(drv_pin, mos_gate):
        r_on = R_0805(value="10")
        d_on = D_BAT165()
        r_off = R_0805(value="4.7")
        d_off = D_BAT165()
        
        net_drv = Net()
        net_gate = Net()
        
        drv_pin += net_drv
        net_drv += r_on[1]
        r_on[2] += d_on[2]
        d_on[1] += net_gate
        
        net_drv += d_off[2]
        d_off[1] += r_off[1]
        r_off[2] += net_gate
        
        mos_gate += net_gate

    create_gate_net(drv[4], q_hs[1])
    create_gate_net(drv[6], q_ls[1])

# Instantiate 3 Phases
add_half_bridge(1, pwm_1h, pwm_1l, vsw_1, "GND_SEC_1")
add_half_bridge(2, pwm_2h, pwm_2l, vsw_2, "GND_SEC_2")
add_half_bridge(3, pwm_3h, pwm_3l, vsw_3, "GND_SEC_3")

ERC()
