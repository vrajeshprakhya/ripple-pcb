from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd_pwr = Net("GND_PWR")
gnd_pri = Net("GND_PRI")
vdd_pri = Net("VDD_PRI")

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

# --- Logic Power Supply (Buck Regulator) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri

# VIN Decoupling
cv_in = C_0805(value="10uF")
cv_in[1] += vin
cv_in[2] += gnd_pri

# Buck Output Filter (SW -> L -> C -> VDD_PRI)
sw_node = Net("BUCK_SW")
u_buck[2] += sw_node
l_buck = Part("test", "L", value="4.7uH", footprint="test:L_0805")
l_buck[1] += sw_node
l_buck[2] += vdd_pri

cv_out = C_0805(value="100uF")
cv_out[1] += vdd_pri
cv_out[2] += gnd_pri

# Unused pins - use separate nets to avoid role conflicts in __NOCONNECT
u_buck[4] += Net("NC_BUCK_FB")
u_buck[5] += Net("NC_BUCK_EN")
u_buck[6] += Net("NC_BUCK_BOOT")

# --- Isolated DC/DCs ---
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
drv1[14] += vdd_pri 
drv1[10] += pwm_1h
drv1[11] += pwm_1l
drv1[5] += vdd_sec1
drv1[8] += vee_sec1
drv1[3] += gnd_sec1
# Mark unused pins as unique NC nets
drv1[1] += Net("NC_D1_1")
drv1[2] += Net("NC_D1_2")
drv1[7] += Net("NC_D1_7")
drv1[12] += Net("NC_D1_12")
drv1[13] += Net("NC_D1_13")
drv1[16] += Net("NC_D1_16")

cd1 = C_0805(value="100nF")
cd1[1] += vdd_sec1
cd1[2] += gnd_sec1

drv2 = Part("test", "UCC21710", footprint="test:UCC21710")
drv2[15] += vdd_pri
drv2[9] += gnd_pri
drv2[14] += vdd_pri
drv2[10] += pwm_2h
drv2[11] += pwm_2l
drv2[5] += vdd_sec2
drv2[8] += vee_sec2
drv2[3] += gnd_sec2
drv2[1] += Net("NC_D2_1")
drv2[2] += Net("NC_D2_2")
drv2[7] += Net("NC_D2_7")
drv2[12] += Net("NC_D2_12")
drv2[13] += Net("NC_D2_13")
drv2[16] += Net("NC_D2_16")

cd2 = C_0805(value="100nF")
cd2[1] += vdd_sec2
cd2[2] += gnd_sec2

# --- MOSFETs and Gate Resistors ---
def add_gate_drive(drv_pin, mos_gate):
    r_on = R_0805(value="10k")
    r_off = R_0805(value="4.7k")
    d_off = D_SOD123()
    drv_pin += r_on[1]
    r_on[2] += mos_gate
    drv_pin += d_off[1]
    d_off[2] += r_off[1]
    r_off[2] += mos_gate

q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

add_gate_drive(drv1[4], q1[1])
add_gate_drive(drv1[6], q2[1])
add_gate_drive(drv2[4], q3[1])
add_gate_drive(drv2[6], q4[1])

# --- Power Stage ---
vin += q1[2]
node_a = Net("NODE_A")
q1[3] += node_a
q2[2] += node_a
q2[3] += gnd_pwr

l_pwr = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_pwr[1,2,3,4,5,6] += node_a
node_b = Net("NODE_B")
l_pwr[7,8,9,10,11,12] += node_b

q3[2] += vout
q3[3] += node_b
q4[2] += node_b
q4[3] += gnd_pwr

# Final Grounding
gnd_sec1 += q2[3]
gnd_sec2 += q4[3]
gnd_pri += gnd_pwr

ERC()
