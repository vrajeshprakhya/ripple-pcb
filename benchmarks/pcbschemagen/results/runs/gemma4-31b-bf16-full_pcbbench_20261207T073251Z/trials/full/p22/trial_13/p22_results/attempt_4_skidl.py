from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pwr = Net("GND_PWR")
gnd_pri = Net("GND_PRI")
vcc_pri = Net("VCC_PRI")

# Phase outputs
vsw1 = Net("VSW_1")
vsw2 = Net("VSW_2")
vsw3 = Net("VSW_3")

# PWM Inputs
pwm1_h = Net("PWM_1_H")
pwm1_l = Net("PWM_1_L")
pwm2_h = Net("PWM_2_H")
pwm2_l = Net("PWM_2_L")
pwm3_h = Net("PWM_3_H")
pwm3_l = Net("PWM_3_L")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Primary Power (Buck Regulator) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri

# Fix: Decoupling on buck_vin (Pin 3)
c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

# Fix: Avoid global NC for pins with different roles to prevent role conflict
# We leave EN (pin 5) unconnected as per datasheet (defaults to enabled)
# u_buck[5] += NC  <-- Removed to avoid role conflict with UCC21710 sense pins

# Bootstrap capacitor for TPS54302 (Pin 6 to Pin 2)
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += u_buck[2]

# Buck inductor and output cap
l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
u_buck[2] += l_buck[1]
l_buck[2] += vcc_pri

c_out = C_0805(value="100uF")
c_out[1] += vcc_pri
c_out[2] += gnd_pri

# Feedback divider for ~5V
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vcc_pri += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

# --- Half-Bridge Phase Generator ---
def add_half_bridge(phase_num, pwm_h, pwm_l, vsw):
    # Isolated Power for this phase
    gnd_sec = Net(f"GND_SEC_{phase_num}")
    vdd_sec = Net(f"VDD_SEC_{phase_num}")
    vee_sec = Net(f"VEE_SEC_{phase_num}")
    
    iso_dc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_dc[1] += vcc_pri
    iso_dc[2] += gnd_pri
    iso_dc[7] += vdd_sec
    iso_dc[6] += gnd_sec
    iso_dc[5] += vee_sec
    
    # Driver
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vcc_pri
    drv[9] += gnd_pri
    drv[14] += vcc_pri # Enable high
    drv[10] += pwm_h
    drv[11] += pwm_l
    drv[5] += vdd_sec
    drv[8] += vee_sec
    drv[3] += gnd_sec # COM
    
    # Decoupling
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_sec
    c_dec[2] += gnd_sec
    
    # MOSFETs
    q_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    
    q_h[2] += vin
    q_h[3] += vsw
    
    q_l[2] += vsw
    q_l[3] += gnd_pwr
    
    # Gate Drive Circuits (Independent Turn-on/off)
    def create_gate_drive(drv_pin, mos_gate):
        net_drv = Net()
        drv_pin += net_drv
        
        # Turn-on path: Driver -> R_on -> Gate
        r_on = R_0805(value="10")
        d_on = D_BAT165() 
        net_drv += r_on[1]
        r_on[2] += mos_gate
        net_drv += d_on[2] # Cathode to driver
        d_on[1] += mos_gate # Anode to gate
        
        # Turn-off path: Driver -> R_off -> Gate
        r_off = R_0805(value="47")
        d_off = D_BAT165() 
        net_drv += r_off[1]
        r_off[2] += mos_gate
        net_drv += d_off[1] # Anode to driver
        d_off[2] += mos_gate # Cathode to gate

    create_gate_drive(drv[4], q_h[1]) # OUTH to HS Gate
    create_gate_drive(drv[6], q_l[1]) # OUTL to LS Gate
    
    # Unused pins - Avoid NC to prevent role conflict with other ICs
    # Leaving them unconnected as per standard practice for non-essential pins

# Instantiate 3 phases
add_half_bridge(1, pwm1_h, pwm1_l, vsw1)
add_half_bridge(2, pwm2_h, pwm2_l, vsw2)
add_half_bridge(3, pwm3_h, pwm3_l, vsw3)

ERC()
