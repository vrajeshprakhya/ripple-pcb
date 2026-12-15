from skidl import *

# Nets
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

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Primary Power Supply (Buck Regulator) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC # EN floating defaults to enabled

# Buck Output Filter
l_buck = L_0805(value="10uH")
u_buck[2] += l_buck[1]
l_buck[2] += vcc_pri
c_buck = C_0805(value="100uF")
vcc_pri += c_buck[1]
c_buck[2] += gnd_pri

# Bootstrap Capacitor for TPS54302
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6] # BOOT
c_boot[2] += u_buck[2] # SW

# Feedback Divider
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vcc_pri += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

# --- Half-Bridge Implementation Function ---
def add_half_bridge(phase_num, pwm_h, pwm_l, vsw_net):
    gnd_sec = Net(f"GND_SEC_{phase_num}")
    vdd_sec = Net(f"VDD_SEC_{phase_num}")
    vee_sec = Net(f"VEE_SEC_{phase_num}")
    
    # Isolated DC/DC for Gate Driver Power
    dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    dcdc[1] += vcc_pri
    dcdc[2] += gnd_pri
    dcdc[7] += vdd_sec
    dcdc[6] += gnd_sec
    dcdc[5] += vee_sec
    
    # Isolated Gate Driver
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vcc_pri
    drv[9] += gnd_pri
    drv[3] += gnd_pri
    drv[14] += vcc_pri # Reset/Enable High
    drv[10] += pwm_h
    drv[11] += pwm_l
    drv[5] += vdd_sec
    drv[8] += vee_sec
    
    # Decoupling for Driver VDD
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_sec
    c_dec[2] += gnd_sec
    
    # MOSFETs
    q_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    
    q_h[2] += vin
    q_h[3] += vsw_net
    q_l[2] += vsw_net
    q_l[3] += gnd_sec
    
    # Gate Drive Networks (Dual Resistor for Turn-on/off control)
    def create_gate_net(drv_pin, mos_gate):
        r_on = R_0805(value="10")
        r_off = R_0805(value="4.7")
        d_on = D_BAT165()
        d_off = D_BAT165()
        
        # Turn-on path: drv -> r_on -> gate
        drv_pin += r_on[1]
        r_on[2] += mos_gate
        # Turn-off path: drv -> r_off -> gate
        drv_pin += r_off[1]
        r_off[2] += mos_gate
        
        # Diodes for steering (Anode=1, Cathode=2)
        # d_on bypasses r_on during discharge (turn-off)
        d_on[1] += r_on[2]
        d_on[2] += r_on[1]
        # d_off bypasses r_off during charge (turn-on)
        d_off[1] += r_off[2]
        d_off[2] += r_off[1]

    create_gate_net(drv[4], q_h[1]) # OUTH to HS Gate
    create_gate_net(drv[6], q_l[1]) # OUTL to LS Gate
    
    # Mark unused pins NC
    drv[1] += NC
    drv[2] += NC
    drv[7] += NC
    drv[12] += NC
    drv[13] += NC
    drv[16] += NC

# Instantiate 3 phases
add_half_bridge(1, pwm_1h, pwm_1l, vsw_1)
add_half_bridge(2, pwm_2h, pwm_2l, vsw_2)
add_half_bridge(3, pwm_3h, pwm_3l, vsw_3)

ERC()
