from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
gnd_pwr = Net("GND_PWR")
gnd_pri = Net("GND_PRI")
vdd_pri = Net("VDD_PRI") # 12V for logic/DC-DC primary

# Isolated Domains
gnd_sec1 = Net("GND_SEC1")
vdd_sec1 = Net("VDD_SEC1")
vee_sec1 = Net("VEE_SEC1")

gnd_sec2 = Net("GND_SEC2")
vdd_sec2 = Net("VDD_SEC2")
vee_sec2 = Net("VEE_SEC2")

# Signal Nets
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Power Supply Section ---
# Buck for primary logic (Assuming input to TPS54302 is stepped down or compatible)
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += vdd_pri # Simplified: SW as output for logic rail
u_buck[4] += NC
u_buck[5] += NC
u_buck[6] += NC
C_0805(value="100nF")[1] += vdd_pri
C_0805(value="100nF")[2] += gnd_pri

# Isolated DC/DCs for Gate Drivers
iso1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso1[1] += vdd_pri
iso1[2] += gnd_pri
iso1[7] += vdd_sec1
iso1[6] += gnd_sec1
iso1[5] += vee_sec1

iso2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso2[1] += vdd_pri
iso2[2] += gnd_pri
iso2[7] += vdd_sec2
iso2[6] += gnd_sec2
iso2[5] += vee_sec2

# --- Gate Drivers ---
drv1 = Part("test", "UCC21710", footprint="test:UCC21710")
drv1[15] += vdd_pri
drv1[9] += gnd_pri
drv1[14] += vdd_pri # Enable
drv1[10] += pwm_1h
drv1[11] += pwm_1l
drv1[5] += vdd_sec1
drv1[8] += vee_sec1
drv1[3] += gnd_sec1
drv1[1] += NC
drv1[2] += NC
drv1[7] += NC
drv1[12] += NC
drv1[13] += NC
drv1[16] += NC
C_0805(value="100nF")[1] += vdd_sec1
C_0805(value="100nF")[2] += gnd_sec1

drv2 = Part("test", "UCC21710", footprint="test:UCC21710")
drv2[15] += vdd_pri
drv2[9] += gnd_pri
drv2[14] += vdd_pri # Enable
drv2[10] += pwm_2h
drv2[11] += pwm_2l
drv2[5] += vdd_sec2
drv2[8] += vee_sec2
drv2[3] += gnd_sec2
drv2[1] += NC
drv2[2] += NC
drv2[7] += NC
drv2[12] += NC
drv2[13] += NC
drv2[16] += NC
C_0805(value="100nF")[1] += vdd_sec2
C_0805(value="100nF")[2] += gnd_sec2

# --- MOSFETs and Gate Resistors ---
# Helper function for separate turn-on/off resistors
def add_gate_drive(drv_pin, mos_gate):
    r_on = R_0805(value="10k")
    r_off = R_0805(value="4.7k")
    d_off = D_SOD123()
    
    drv_pin += r_on[1]
    r_on[2] += mos_gate
    
    drv_pin += d_off[1] # Anode to driver (for turn-off)
    d_off[2] += r_off[1]
    r_off[2] += mos_gate

q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

add_gate_drive(drv1[4], q1[1]) # High side 1
add_gate_drive(drv1[6], q2[1]) # Low side 1
add_gate_drive(drv2[4], q3[1]) # High side 2
add_gate_drive(drv2[6], q4[1]) # Low side 2

# --- Power Stage Connections ---
# Bridge 1
vin += q1[2]
node_a = Net("NODE_A")
q1[3] += node_a
q2[2] += node_a
q2[3] += gnd_pwr

# Inductor
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l1[1,2,3,4,5,6] += node_a
node_b = Net("NODE_B")
l1[7,8,9,10,11,12] += node_b

# Bridge 2
q3[2] += vout
q3[3] += node_b
q4[2] += node_b
q4[3] += gnd_pwr

# Grounding for drivers
gnd_sec1 += q2[3]
gnd_sec2 += q4[3]
gnd_pri += gnd_pwr

ERC()
