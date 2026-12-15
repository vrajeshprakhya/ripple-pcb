from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd_pri = Net("GND_PRI")

# Isolated Domains
gnd_hb1 = Net("GND_HB1")
gnd_hb2 = Net("GND_HB2")
vdd_hb1 = Net("VDD_HB1")
vee_hb1 = Net("VEE_HB1")
vdd_hb2 = Net("VDD_HB2")
vee_hb2 = Net("VEE_HB2")

# Logic Power
vcc_pri = Net("VCC_PRI")

# Control Signals
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Internal Power Nodes
sw_node_1 = Net("SW_NODE_1")
sw_node_2 = Net("SW_NODE_2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")

# --- Auxiliary Power Supply (VIN -> VCC_PRI) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += vcc_pri # Using SW as output for simplicity in this template
u_buck[5] += NC
u_buck[4] += vcc_pri # Feedback loop simplified
u_buck[6] += vcc_pri
c_buck_dec = C_0805(value="100nF")
c_buck_dec[1] += vcc_pri
c_buck_dec[2] += gnd_pri

# --- Isolated Power Supplies for Drivers ---
# Driver 1 Power
iso1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso1[1] += vcc_pri
iso1[2] += gnd_pri
iso1[7] += vdd_hb1
iso1[6] += gnd_hb1
iso1[5] += vee_hb1

# Driver 2 Power
iso2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso2[1] += vcc_pri
iso2[2] += gnd_pri
iso2[7] += vdd_hb2
iso2[6] += gnd_hb2
iso2[5] += vee_hb2

# --- Gate Driver 1 (Half-Bridge 1) ---
drv1 = Part("test", "UCC21710", footprint="test:UCC21710")
drv1[15] += vcc_pri
drv1[9] += gnd_pri
drv1[5] += vdd_hb1
drv1[8] += vee_hb1
drv1[3] += gnd_hb1
drv1[10] += pwm_1h
drv1[11] += pwm_1l
drv1[14] += vcc_pri
drv1[12] += NC
drv1[13] += NC
drv1[1] += NC
drv1[2] += NC
drv1[7] += NC
drv1[16] += NC

# --- Gate Driver 2 (Half-Bridge 2) ---
drv2 = Part("test", "UCC21710", footprint="test:UCC21710")
drv2[15] += vcc_pri
drv2[9] += gnd_pri
drv2[5] += vdd_hb2
drv2[8] += vee_hb2
drv2[3] += gnd_hb2
drv2[10] += pwm_2h
drv2[11] += pwm_2l
drv2[14] += vcc_pri
drv2[12] += NC
drv2[13] += NC
drv2[1] += NC
drv2[2] += NC
drv2[7] += NC
drv2[16] += NC

# --- MOSFETs and Gate Resistors ---
def add_gate_drive(driver_pin, mosfet_gate, gnd_ref):
    # Turn-on path
    r_on = R_0805(value="10")
    # Turn-off path
    r_off = R_0805(value="10")
    d_off = D_SOD123()
    
    driver_pin += r_on[1]
    driver_pin += d_off[1]
    
    r_on[2] += mosfet_gate
    d_off[2] += r_off[1]
    r_off[2] += mosfet_gate

# Half-Bridge 1
q1 = MOSFET() # High side
q2 = MOSFET() # Low side
add_gate_drive(drv1[4], q1[1], gnd_hb1)
add_gate_drive(drv1[6], q2[1], gnd_hb1)
q1[2] += vin
q1[3] += sw_node_1
q2[2] += sw_node_1
q2[3] += gnd_hb1

# Half-Bridge 2
q3 = MOSFET() # High side
q4 = MOSFET() # Low side
add_gate_drive(drv2[4], q3[1], gnd_hb2)
add_gate_drive(drv2[6], q4[1], gnd_hb2)
q3[2] += sw_node_2
q3[3] += vout
q4[2] += vout
q4[3] += gnd_hb2

# --- Power Stage ---
l_main = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_main[1,2,3,4,5,6] += sw_node_1
l_main[7,8,9,10,11,12] += sw_node_2

# --- Decoupling and Filtering ---
# Driver 1
c_vdd1 = C_0805(value="100nF")
c_vdd1[1] += vdd_hb1
c_vdd1[2] += gnd_hb1
c_vee1 = C_0805(value="100nF")
c_vee1[1] += gnd_hb1
c_vee1[2] += vee_hb1

# Driver 2
c_vdd2 = C_0805(value="100nF")
c_vdd2[1] += vdd_hb2
c_vdd2[2] += gnd_hb2
c_vee2 = C_0805(value="100nF")
c_vee2[1] += gnd_hb2
c_vee2[2] += vee_hb2

# Bulk caps
c_in = C_film(value="1uF")
c_in[1] += vin
c_in[2] += gnd_pri

c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += gnd_hb2

ERC()
