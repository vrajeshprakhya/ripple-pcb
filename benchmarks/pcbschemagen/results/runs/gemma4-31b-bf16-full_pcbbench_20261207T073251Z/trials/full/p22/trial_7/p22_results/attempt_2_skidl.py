from skidl import *

# Nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_pri = Net("VDD_PRI") # 12V logic rail

# Phase outputs
vsw1 = Net("VSW_1")
vsw2 = Net("VSW_2")
vsw3 = Net("VSW_3")

# Input signals
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")
pwm_3h = Net("PWM_3_H")
pwm_3l = Net("PWM_3_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Primary Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC # EN floating defaults to enabled

# Buck Output Filter
l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
c_buck = C_0805(value="100uF")
u_buck[2] += l_buck[1]
l_buck[2] += vdd_pri
c_buck[1] += vdd_pri
c_buck[2] += gnd_pri

# BOOT Capacitor (Fixes ERC: Pin 6 must be connected)
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6] # BOOT
c_boot[2] += u_buck[2] # SW

# Feedback divider for 12V
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vdd_pri += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

# Primary Decoupling
c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vdd_pri
c_dec_buck[2] += gnd_pri

def create_half_bridge(phase_idx, pwm_h, pwm_l, vsw_net):
    # Isolation Domain Nets
    gnd_sec = Net(f"GND_SEC_{phase_idx}")
    vdd_sec = Net(f"VDD_SEC_{phase_idx}")
    vee_sec = Net(f"VEE_SEC_{phase_idx}")

    # Isolated DC/DC
    dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    dcdc[1] += vdd_pri
    dcdc[2] += gnd_pri
    dcdc[7] += vdd_sec
    dcdc[6] += gnd_sec
    dcdc[5] += vee_sec
    
    # Decoupling for DC/DC
    c_vdd = C_0805(value="1uF")
    c_vdd[1] += vdd_sec
    c_vdd[2] += gnd_sec
    c_vee = C_0805(value="1uF")
    c_vee[1] += vee_sec
    c_vee[2] += gnd_sec

    # Gate Driver
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vdd_pri
    drv[9] += gnd_pri
    drv[3] += gnd_pri
    drv[14] += vdd_pri # Enable high
    drv[10] += pwm_h
    drv[11] += pwm_l
    drv[5] += vdd_sec
    drv[8] += vee_sec
    
    # Mark unused pins NC
    drv[12] += NC # RDY
    drv[13] += NC # FLT
    drv[1] += NC  # AIN
    drv[2] += NC  # OC
    drv[7] += NC  # CLMPI
    drv[16] += NC # APWM
    
    # Driver decoupling
    c_dec_drv = C_0805(value="100nF")
    c_dec_drv[1] += vdd_sec
    c_dec_drv[2] += gnd_sec

    # MOSFETs
    q_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    
    q_h[2] += vin
    q_h[3] += vsw_net
    q_l[2] += vsw_net
    q_l[3] += gnd_sec

    # Gate Resistor Networks (Turn-on/off speed control)
    def add_gate_network(drv_pin, q_gate):
        r_on = R_0805(value="10")
        r_off = R_0805(value="4.7")
        d_on = D_BAT165()
        d_off = D_BAT165()
        
        # Turn-on path: Driver -> R_on -> Gate
        drv_pin += r_on[1]
        r_on[2] += q_gate
        
        # Turn-off path: Driver -> R_off -> Gate
        drv_pin += r_off[1]
        r_off[2] += q_gate
        
        # Diodes to bypass resistors for opposite transitions
        # d_on allows fast turn-off bypassing r_on
        d_on[1] += q_gate
        d_on[2] += drv_pin
        # d_off allows fast turn-on bypassing r_off
        d_off[1] += drv_pin
        d_off[2] += q_gate
        
    add_gate_network(drv[4], q_h[1])
    add_gate_network(drv[6], q_l[1])

# Instantiate 3 phases
create_half_bridge(1, pwm_1h, pwm_1l, vsw1)
create_half_bridge(2, pwm_2h, pwm_2l, vsw2)
create_half_bridge(3, pwm_3h, pwm_3l, vsw3)

ERC()
