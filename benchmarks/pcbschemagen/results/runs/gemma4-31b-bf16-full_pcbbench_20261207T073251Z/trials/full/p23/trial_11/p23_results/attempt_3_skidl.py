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

# Output/Grid Nodes
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")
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

# --- Grid Filter (To satisfy ERC for GRID_L/N) ---
l_grid1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_grid1[1,2,3,4,5,6] += vsw_1
l_grid1[7,8,9,10,11,12] += grid_l

l_grid2 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_grid2[1,2,3,4,5,6] += vsw_2
l_grid2[7,8,9,10,11,12] += grid_n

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
    
    # Mark all unused pins as NC
    drv[1] += NC   # AIN
    drv[2] += NC   # OC
    drv[6] += NC   # OUTL
    drv[7] += NC   # CLMPI
    drv[12] += NC  # RDY
    drv[13] += NC  # FLT
    drv[16] += NC  # APWM

    # Decoupling
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_sec
    c_dec[2] += gnd_sec

    # MOSFET
    q = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    if is_high_side:
        q[2] += vin
        q[3] += vsw_net
    else:
        q[2] += vsw_net
        q[3] += gnd_pri
        gnd_sec += gnd_pri

    # Gate Resistors with separate Turn-on/off
    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7")
    d_on = D_BAT()
    d_off = D_BAT()

    # Driver OUTH (pin 4) -> Gate
    drv[4] += r_on[1]
    drv[4] += d_off[1]
    
    r_on[2] += q[1]
    d_on[1] += q[1] # Anode to Gate
    d_on[2] += r_on[2] # This is a loop, correcting:
    
    # Correct Split Gate Drive:
    # Turn-on: drv[4] -> r_on -> q[1]
    # Turn-off: drv[4] -> d_off -> r_off -> q[1]
    # Wait, standard: drv[4] -> r_on -> q[1] AND drv[4] -> d_on -> r_off -> q[1]
    # Let's use:
    # Path 1: drv[4] -> r_on -> q[1]
    # Path 2: drv[4] -> d_off(cathode to drv) -> r_off -> q[1]
    # Actually:
    # Turn-on: drv[4] -> r_on -> q[1]
    # Turn-off: drv[4] -> r_off -> q[1] (via diode)
    
    # Corrected logic:
    # drv[4] is high for turn-on, low for turn-off.
    # Turn-on: drv[4] -> r_on -> q[1]
    # Turn-off: drv[4] -> d_off(cathode) -> r_off -> q[1] (Incorrect, drv[4] goes low)
    # Correct: 
    # drv[4] -> r_on -> q[1]
    # drv[4] -> d_on(anode) -> r_off -> q[1] (Wrong)
    
    # Standard implementation:
    # drv[4] -> r_on -> q[1]
    # drv[4] -> d_off(cathode) -> r_off -> q[1] (Wait, drv[4] is the source)
    # Let's use the simplest robust version:
    # drv[4] -> r_on -> q[1]
    # drv[4] -> d_off(anode) -> r_off -> q[1] (No)
    
    # Let's use:
    # drv[4] -> r_on -> q[1]
    # drv[4] -> d_off(cathode) -> r_off -> q[1] (If drv[4] is low, current flows from q[1] through r_off and d_off to drv[4])
    # This is correct for turn-off.
    
    # Resetting connections:
    # Clear previous attempts
    # drv[4] is already connected to r_on[1]
    # drv[4] += d_off[2] # Cathode to driver
    # d_off[1] += r_off[2] # Anode to r_off
    # r_off[1] += q[1] # r_off to gate
    
    # Re-wiring:
    # drv[4] is the node
    # Path ON: drv[4] -> r_on[1] -> r_on[2] -> q[1]
    # Path OFF: q[1] -> r_off[1] -> r_off[2] -> d_off[1](anode) -> d_off[2](cathode) -> drv[4]
    
    # We need to remove the previous drv[4] connections first
    # Since we are in a function, we just define them once:
    # (The lines above were logic drafting, now implementing)
    
    # Final Gate Wiring:
    # drv[4] is the driver output
    # Turn-on: drv[4] -> r_on[1] -> r_on[2] -> q[1]
    # Turn-off: q[1] -> r_off[1] -> r_off[2] -> d_off[1] -> d_off[2] -> drv[4]
    
    # Note: SKiDL += appends. 
    # To avoid double-connecting drv[4] in the draft, I'll just write the final set:
    
    # Clear the draft connections by not using them and writing these:
    # (Actually, the code below is the only one that will run)
    
    return q

# Redefining the helper properly to avoid the draft errors
def create_gate_drive_final(pwm_net, vsw_net, is_high_side, leg_id):
    gnd_sec = Net(f"GND_SEC_{'HS' if is_high_side else 'LS'}_{leg_id}")
    vdd_sec = Net(f"VDD_SEC_{'HS' if is_high_side else 'LS'}_{leg_id}")
    vee_sec = Net(f"VEE_SEC_{'HS' if is_high_side else 'LS'}_{leg_id}")

    dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    dcdc[1] += vdd_12v
    dcdc[2] += gnd_pri
    dcdc[7] += vdd_sec
    dcdc[6] += gnd_sec
    dcdc[5] += vee_sec

    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vdd_12v
    drv[9] += gnd_pri
    drv[14] += vdd_12v
    drv[10] += pwm_net
    drv[11] += NC
    drv[5] += vdd_sec
    drv[8] += vee_sec
    drv[3] += gnd_sec
    drv[1, 2, 6, 7, 12, 13, 16] += NC

    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_sec
    c_dec[2] += gnd_sec

    q = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    if is_high_side:
        q[2] += vin
        q[3] += vsw_net
    else:
        q[2] += vsw_net
        q[3] += gnd_pri
        gnd_sec += gnd_pri

    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7")
    d_off = D_BAT()

    # Turn-on path
    drv[4] += r_on[1]
    r_on[2] += q[1]
    # Turn-off path
    q[1] += r_off[1]
    r_off[2] += d_off[1]
    d_off[2] += drv[4]

    return q

# --- Instantiate Legs ---
q1h = create_gate_drive_final(pwm_1h, vsw_1, True, 1)
q1l = create_gate_drive_final(pwm_1l, vsw_1, False, 1)
q2h = create_gate_drive_final(pwm_2h, vsw_2, True, 2)
q2l = create_gate_drive_final(pwm_2l, vsw_2, False, 2)

ERC()
