from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vcc_pri = Net("VCC_PRI")

# Phase outputs
vsw1 = Net("VSW_1")
vsw2 = Net("VSW_2")
vsw3 = Net("VSW_3")
gnd_pwr = Net("GND_PWR")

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
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Primary Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC
l_buck = L_0805(value="10uH")
u_buck[2] += l_buck[1]
l_buck[2] += vcc_pri
c_buck = C_0805(value="100uF")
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

# --- Half-Bridge Generator ---
def add_half_bridge(phase_num, pwm_h, pwm_l, vsw_net):
    # Isolated GND and VDD for this phase
    gnd_sec = Net(f"GND_SEC_{phase_num}")
    vdd_sec = Net(f"VDD_SEC_{phase_num}")
    
    # Isolated DC/DC
    dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    dcdc[1] += vcc_pri
    dcdc[2] += gnd_pri
    dcdc[7] += vdd_sec
    dcdc[6] += gnd_sec
    dcdc[5] += gnd_sec # -VOUT tied to 0V
    
    # Gate Driver
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vcc_pri
    drv[9] += gnd_pri
    drv[3] += gnd_pri
    drv[14] += vcc_pri # Enable
    drv[10] += pwm_h
    drv[11] += pwm_l
    drv[5] += vdd_sec
    drv[8] += gnd_sec
    drv[2] += NC
    drv[1] += NC
    drv[7] += NC
    drv[12] += NC
    drv[13] += NC
    drv[16] += NC
    
    # Decoupling for driver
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
    
    # Gate Drive Circuits (Turn-on/off control)
    def create_gate_drive(drv_pin, mos_gate_pin):
        # R_on path (Current flows drv -> R_on -> gate)
        r_on = R_0805(value="10")
        # D_on bypasses R_on during turn-off (Current flows gate -> D_on -> drv)
        d_on = D_BAT165()
        
        # R_off path (Current flows drv -> R_off -> gate during turn-off)
        # Wait, standard logic: R_on for charge, R_off for discharge.
        # Turn-on: drv(H) -> R_on -> gate. Diode d_off must be reverse biased.
        # Turn-off: drv(L) <- R_off <- gate. Diode d_on must be forward biased.
        
        r_off = R_0805(value="4.7")
        d_off = D_BAT165()
        
        # Connections for Turn-On branch
        drv_pin += r_on[1]
        r_on[2] += mos_gate_pin
        # Diode d_on parallel to r_on: Anode to gate, Cathode to drv (for fast discharge)
        d_on[1] += mos_gate_pin # Anode
        d_on[2] += drv_pin      # Cathode
        
        # Connections for Turn-Off branch
        drv_pin += r_off[1]
        r_off[2] += mos_gate_pin
        # Diode d_off parallel to r_off: Anode to drv, Cathode to gate (for fast charge)
        d_off[1] += drv_pin     # Anode
        d_off[2] += mos_gate_pin # Cathode
        
    create_gate_drive(drv[4], q_h[1])
    create_gate_drive(drv[6], q_l[1])

# Instantiate 3 phases
add_half_bridge(1, pwm1_h, pwm1_l, vsw1)
add_half_bridge(2, pwm2_h, pwm2_l, vsw2)
add_half_bridge(3, pwm3_h, pwm3_l, vsw3)

ERC()
