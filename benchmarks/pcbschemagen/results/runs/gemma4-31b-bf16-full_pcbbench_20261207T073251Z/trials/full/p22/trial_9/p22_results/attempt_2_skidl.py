from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
gnd_pwr = Net("GND_PWR")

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

# Power Rails
vcc_pri = Net("VCC_PRI")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Primary Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC # EN floating = enabled

# Boot strap capacitor for the internal high-side switch (Fixes ERC pin 6)
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6] # BOOT
c_boot[2] += u_buck[2] # SW

# Power Inductor and Output Cap
l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
c_out = C_0805(value="100uF")
u_buck[2] += l_buck[1]
l_buck[2] += vcc_pri
vcc_pri += c_out[1]
c_out[2] += gnd_pri

# Feedback divider for 5V
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="2.2k")
vcc_pri += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

# --- Half-Bridge Generator ---
def create_half_bridge(phase_idx, pwm_h, pwm_l, vsw_net):
    # Domain grounds
    gnd_sec = Net(f"GND_SEC_{phase_idx}")
    vdd_sec = Net(f"VDD_SEC_{phase_idx}")
    
    # Isolated DC/DC
    dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    dcdc[1] += vcc_pri
    dcdc[2] += gnd_pri
    dcdc[7] += vdd_sec
    dcdc[6] += gnd_sec
    dcdc[5] += gnd_sec # -VOUT connected to secondary ground
    
    # Gate Driver
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vcc_pri
    drv[9] += gnd_pri
    drv[3] += gnd_pri
    drv[5] += vdd_sec
    drv[8] += gnd_sec
    drv[14] += vcc_pri # Enable (Reset_n/EN)
    drv[10] += pwm_h
    drv[11] += pwm_l
    
    # Decoupling
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_sec
    c_dec[2] += gnd_sec
    
    # MOSFETs
    q_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    
    q_h[2] += vin
    q_h[3] += vsw_net
    q_l[2] += vsw_net
    q_l[3] += gnd_pwr
    
    # Gate Resistor Networks (Separate Turn-on/off)
    def add_gate_network(drv_pin, mos_gate):
        net_drv = Net()
        drv[drv_pin] += net_drv
        
        # Turn-on path: Resistor + Diode (Diode allows fast turn-off)
        r_on = R_0805(value="10")
        d_on = D_BAT165()
        net_drv += r_on[1]
        r_on[2] += mos_gate
        mos_gate += d_on[1] # Anode
        d_on[2] += net_drv   # Cathode
        
        # Turn-off path: Resistor + Diode (Diode allows fast turn-on)
        r_off = R_0805(value="4.7")
        d_off = D_BAT165()
        net_drv += d_off[1] # Anode
        d_off[2] += r_off[1] # Cathode
        r_off[2] += mos_gate

    add_gate_network(4, q_h[1]) # OUTH
    add_gate_network(6, q_l[1]) # OUTL
    
    # Unused pins
    drv[1] += NC
    drv[2] += NC
    drv[7] += NC
    drv[12] += NC
    drv[13] += NC
    drv[16] += NC

# Instantiate 3 phases
create_half_bridge(1, pwm_1h, pwm_1l, vsw_1)
create_half_bridge(2, pwm_2h, pwm_2l, vsw_2)
create_half_bridge(3, pwm_3h, pwm_3l, vsw_3)

ERC()
