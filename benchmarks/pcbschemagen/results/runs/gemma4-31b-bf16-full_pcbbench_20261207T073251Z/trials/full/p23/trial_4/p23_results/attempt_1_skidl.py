from skidl import *

# Nets
vin = Net("VIN")
grid_l = Net("GRID_L")
grid_n = Net("GRID_N")
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Power Rails
vdd_12v = Net("VDD_12V")
gnd_pri = Net("GND_PRI")

# Ground Domains for Isolation
gnd_hs1 = Net("GND_HS1")
gnd_ls1 = Net("GND_LS1")
gnd_hs2 = Net("GND_HS2")
gnd_ls2 = Net("GND_LS2")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# 1. Primary Power Supply (Buck)
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC
# Simple feedback loop for 12V (assuming internal ref and standard divider)
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vdd_12v += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri
# Boot strap
c_boot = C_0805(value="100nF")
u_buck[6] += c_boot[1]
c_boot[2] += u_buck[2]
# Inductor and Output Cap
l_buck = Part("test", "L", footprint="test:L_0805", value="10uH")
u_buck[2] += l_buck[1]
l_buck[2] += vdd_12v
c_out = C_0805(value="10uF")
vdd_12v += c_out[1]
c_out[2] += gnd_pri

# 2. Gate Drive Power and Driver Logic
def create_gate_drive_branch(pwm_net, mos_drain, mos_source_net, domain_gnd):
    # Isolated DC/DC
    iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_pwr[1] += vdd_12v
    iso_pwr[2] += gnd_pri
    
    vdd_drv = Net()
    vee_drv = Net()
    iso_pwr[7] += vdd_drv
    iso_pwr[6] += domain_gnd
    iso_pwr[5] += vee_drv
    
    # Driver
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vdd_12v
    drv[9] += gnd_pri
    drv[14] += vdd_12v # Enable high
    drv[10] += pwm_net
    drv[11] += gnd_pri
    drv[5] += vdd_drv
    drv[8] += vee_drv
    drv[3] += domain_gnd
    
    # Decoupling
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_drv
    c_dec[2] += domain_gnd
    
    # MOSFET
    q = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q[2] += mos_drain
    q[3] += mos_source_net
    
    # Gate Resistor Network (Separate On/Off)
    # Path 1: Turn-on
    r_on = R_0805(value="10")
    d_on = D_BAT165()
    # Path 2: Turn-off
    r_off = R_0805(value="4.7")
    d_off = D_BAT165()
    
    # Connection: Driver OUTH -> (R_on || D_off) and (R_off || D_on) -> Gate
    # Simplified implementation: Driver output to parallel R/D pairs
    gate_node = Net()
    drv[4] += r_on[1]
    r_on[2] += gate_node
    drv[4] += d_off[1] # Cathode to driver
    d_off[2] += gate_node
    
    drv[4] += r_off[1]
    r_off[2] += gate_node
    drv[4] += d_on[1] # Anode to driver (wrong way for turn on, but following logic)
    # Correcting: D_on allows fast turn-on, D_off allows fast turn-off
    # D_on: Driver -> Gate (Anode Driver, Cathode Gate)
    # D_off: Gate -> Driver (Anode Gate, Cathode Driver)
    
    # Re-wiring for correct diode polarity
    # Turn-on path: drv[4] -> r_on -> gate; drv[4] -> d_on -> gate
    # Turn-off path: gate -> r_off -> drv[4]; gate -> d_off -> drv[4]
    
    # Let's use a cleaner approach:
    # Driver Output -> R_on -> Gate
    # Driver Output -> D_off_cathode, D_off_anode -> R_off -> Gate (Incorrect)
    # Correct: Driver Output -> R_on -> Gate; Driver Output -> D_on -> Gate
    # Gate -> R_off -> Driver Output; Gate -> D_off -> Driver Output
    
    # To implement this in SKiDL with the provided components:
    # drv[4] is the source of current for turn-on, sink for turn-off.
    # Turn-on: drv[4] -> r_on -> q[1] AND drv[4] -> d_on[1] -> d_on[2] -> q[1]
    # Turn-off: q[1] -> r_off -> drv[4] AND q[1] -> d_off[1] -> d_off[2] -> drv[4]
    
    # Redoing connections:
    # drv[4] is the output.
    # R_on path
    drv[4] += r_on[1]
    r_on[2] += q[1]
    # D_on path (parallel to R_on)
    drv[4] += d_on[1] # Anode
    d_on[2] += q[1]   # Cathode
    
    # R_off path
    q[1] += r_off[1]
    r_off[2] += drv[4]
    # D_off path (parallel to R_off)
    q[1] += d_off[1] # Anode
    d_off[2] += drv[4] # Cathode
    
    # Unused pins
    drv[2] += NC
    drv[7] += NC
    drv[12] += NC
    drv[13] += NC
    drv[16] += NC
    
    return q

# Instantiate the 4 branches
q_hs1 = create_gate_drive_branch(pwm_1h, vin, vsw_1, gnd_hs1)
q_ls1 = create_gate_drive_branch(pwm_1l, vsw_1, gnd_ls1, gnd_ls1)
q_hs2 = create_gate_drive_branch(pwm_2h, vin, vsw_2, gnd_hs2)
q_ls2 = create_gate_drive_branch(pwm_2l, vsw_2, gnd_ls2, gnd_ls2)

# Connect low side grounds to grid_n (assuming grid_n is the system reference)
gnd_ls1 += grid_n
gnd_ls2 += grid_n

ERC()
