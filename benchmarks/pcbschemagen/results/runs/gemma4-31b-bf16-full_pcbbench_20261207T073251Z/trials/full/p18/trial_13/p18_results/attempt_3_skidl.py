from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
sw_node = Net("SW_NODE")

# Ground Domains
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# Power Rails
vcc_12v = Net("VCC_12V")
vdd_sec = Net("VDD_SEC")
vee_sec = Net("VEE_SEC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# 1. Auxiliary Power Supply (100V -> 12V)
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += vcc_12v 
u_buck[4] += vcc_12v # Feedback simplified
u_buck[5] += NC
u_buck[6] += NC

c_buck_in = C_0805(value="10uF")
c_buck_in[1] += vin
c_buck_in[2] += gnd_pri

c_buck_out = C_0805(value="100uF")
c_buck_out[1] += vcc_12v
c_buck_out[2] += gnd_pri

# 2. Isolated DC/DC for Gate Driver
u_iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso_pwr[1] += vcc_12v
u_iso_pwr[2] += gnd_pri
u_iso_pwr[7] += vdd_sec
u_iso_pwr[6] += gnd_sec
u_iso_pwr[5] += vee_sec

# 3. Isolated Gate Driver
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_12v
u_drv[9] += gnd_pri
u_drv[3] += gnd_pri
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[14] += vcc_12v # Enable
u_drv[5] += vdd_sec
u_drv[8] += vee_sec
u_drv[1, 2, 7, 12, 13, 16] += NC

# Decoupling
c_drv_pri = C_0805(value="100nF")
c_drv_pri[1] += vcc_12v
c_drv_pri[2] += gnd_pri

c_drv_sec = C_0805(value="100nF")
c_drv_sec[1] += vdd_sec
c_drv_sec[2] += gnd_sec

# 4. Power Stage
l_boost = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_boost[1,2,3,4,5,6] += vin
l_boost[7,8,9,10,11,12] += sw_node

q_low = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_low[2] += sw_node
q_low[3] += gnd_sec

q_high = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_high[2] += vout
q_high[3] += sw_node

# 5. Gate Drive Circuits (Asymmetric Turn-on/off)
def apply_gate_drive(drv_pin, gate_pin):
    # Turn-on path: Driver -> R_on -> D_on -> Gate
    # Turn-off path: Driver -> R_off -> D_off -> Gate
    # Diodes are oriented to separate the paths
    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7k")
    d_on = D_SOD123()
    d_off = D_SOD123()
    
    # Path 1: Charging (Turn-on)
    drv_pin += r_on[1]
    r_on[2] += d_on[1] # Anode
    d_on[2] += gate_pin # Cathode
    
    # Path 2: Discharging (Turn-off)
    drv_pin += r_off[1]
    r_off[2] += d_off[2] # Cathode
    d_off[1] += gate_pin # Anode

apply_gate_drive(u_drv[6], q_low[1])  # OUTL -> Low-side Gate
apply_gate_drive(u_drv[4], q_high[1]) # OUTH -> High-side Gate

# Output Filter
c_out = Part("test", "C_film", footprint="test:C_film")
c_out[1] += vout
c_out[2] += gnd_sec

ERC()
