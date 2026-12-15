from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_12v = Net("VDD_12V")

# PWM Inputs
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Output Nodes
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Grid Nodes
grid_l = Net("GRID_L")
grid_n = Net("GRID_N")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Primary Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC
# Simplified buck feedback/boot for schematic connectivity
l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
c_buck = C_0805(value="100uF")
u_buck[2] += l_buck[1]
l_buck[2] += vdd_12v
c_buck[1] += vdd_12v
c_buck[2] += gnd_pri
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vdd_12v += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri
u_buck[6] += u_buck[2] # Boot strap

# --- Helper for Gate Drive Stage ---
def create_gate_drive(pwm_net, vsw_net, is_high_side, leg_id):
    # Isolation Domain Nets
    gnd_sec = Net(f"GND_SEC_{'HS' if is_high_side else 'LS'}_{leg_id}")
    vdd_sec = Net(f"VDD_SEC_{'HS' if is_high_side else 'LS'}_{leg_id}")
    vee_sec = Net(f"VEE_SEC_{'HS' if is_high_side else 'LS'}_{leg_id}")

    # Isolated DC/DC
    dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    dcdc[1] += vdd_12v
    dcdc[2] += gnd_pri
    dcdc[7] += vdd_sec
    dcdc[6] += gnd_sec
    dcdc[5] += vee_sec

    # Driver
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vdd_12v
    drv[9] += gnd_pri
    drv[14] += vdd_12v # Enable
    drv[10] += pwm_net
    drv[11] += NC
    drv[5] += vdd_sec
    drv[8] += vee_sec
    drv[3] += gnd_sec
    
    # Decoupling
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_sec
    c_dec[2] += gnd_sec

    # MOSFET
    q = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q[2] += vin if is_high_side else vsw_net
    q[3] += gnd_sec
    if not is_high_side:
        q[2] += vin # This is a simplification for the H-bridge structure
        # Correcting: High side Drain=VIN, Low side Drain=VSW, Low side Source=GND
        pass 
    
    # Correcting MOSFET connections for H-bridge
    if is_high_side:
        q[2] += vin
        q[3] += vsw_net
    else:
        q[2] += vsw_net
        q[3] += gnd_pri # Low side source to primary ground for simplicity or isolated
        # For true isolation, use gnd_sec
        q[3] += gnd_sec
        gnd_sec += gnd_pri if not is_high_side else NC # Low side ref is usually GND_PRI

    # Gate Resistors with separate Turn-on/off
    # Driver OUTH is pin 4
    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7")
    d_on = D_BAT()
    d_off = D_BAT()

    drv[4] += r_on[1]
    drv[4] += d_off[1]
    
    r_on[2] += q[1]
    r_on[2] += d_on[2]
    
    d_off[2] += r_off[1]
    r_off[2] += q[1]

    return q

# --- Instantiate Legs ---
# Leg 1
q1h = create_gate_drive(pwm_1h, vsw_1, True, 1)
q1l = create_gate_drive(pwm_1l, vsw_1, False, 1)

# Leg 2
q2h = create_gate_drive(pwm_2h, vsw_2, True, 2)
q2l = create_gate_drive(pwm_2l, vsw_2, False, 2)

# Final connections for Low Side Sources to GND_PRI
# (The helper already connects q[3] to gnd_sec, we ensure LS gnd_sec = gnd_pri)
# In the helper: if not is_high_side: gnd_sec += gnd_pri

ERC()
