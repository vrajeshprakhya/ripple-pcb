from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd_pri = Net("GND_PRI")
gnd_sec_1 = Net("GND_SEC_1")
gnd_sec_2 = Net("GND_SEC_2")

# Control signals
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Power rails
vdd_pri = Net("VDD_PRI") 
vdd_sec_1 = Net("VDD_SEC_1")
vee_sec_1 = Net("VEE_SEC_1")
vdd_sec_2 = Net("VDD_SEC_2")
vee_sec_2 = Net("VEE_SEC_2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")

# --- Auxiliary Power (TPS54302 Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
# Use unique nets for unused pins to avoid role conflicts in NC net
u_buck[5] += Net("BUCK_EN_NC") 

l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
l_buck[1] += u_buck[2] 
l_buck[2] += vdd_pri

r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vdd_pri += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

c_vout_dec = C_0805(value="10uF")
c_vout_dec[1] += vdd_pri
c_vout_dec[2] += gnd_pri

c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += u_buck[2]

# --- Isolated DC/DCs ---
iso1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso1[1] += vdd_pri
iso1[2] += gnd_pri
iso1[7] += vdd_sec_1
iso1[6] += gnd_sec_1
iso1[5] += vee_sec_1

iso2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso2[1] += vdd_pri
iso2[2] += gnd_pri
iso2[7] += vdd_sec_2
iso2[6] += gnd_sec_2
iso2[5] += vee_sec_2

# --- Gate Driver 1 ---
u_drv1 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv1[15] += vdd_pri
u_drv1[9] += gnd_pri
u_drv1[3] += gnd_pri
u_drv1[14] += vdd_pri
u_drv1[10] += pwm_1h
u_drv1[11] += pwm_1l
u_drv1[5] += vdd_sec_1
u_drv1[8] += vee_sec_1
# Assign unique nets to avoid role conflict in NC
u_drv1[1] += Net("DRV1_AIN_NC")
u_drv1[2] += Net("DRV1_OC_NC")
u_drv1[7] += Net("DRV1_CLMP_NC")
u_drv1[12] += Net("DRV1_RDY_NC")
u_drv1[13] += Net("DRV1_FLT_NC")
u_drv1[16] += Net("DRV1_APWM_NC")

c_drv1_dec = C_0805(value="100nF")
c_drv1_dec[1] += vdd_sec_1
c_drv1_dec[2] += gnd_sec_1

# --- Gate Driver 2 ---
u_drv2 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv2[15] += vdd_pri
u_drv2[9] += gnd_pri
u_drv2[3] += gnd_pri
u_drv2[14] += vdd_pri
u_drv2[10] += pwm_2h
u_drv2[11] += pwm_2l
u_drv2[5] += vdd_sec_2
u_drv2[8] += vee_sec_2
u_drv2[1] += Net("DRV2_AIN_NC")
u_drv2[2] += Net("DRV2_OC_NC")
u_drv2[7] += Net("DRV2_CLMP_NC")
u_drv2[12] += Net("DRV2_RDY_NC")
u_drv2[13] += Net("DRV2_FLT_NC")
u_drv2[16] += Net("DRV2_APWM_NC")

c_drv2_dec = C_0805(value="100nF")
c_drv2_dec[1] += vdd_sec_2
c_drv2_dec[2] += gnd_sec_2

# --- Power Stage MOSFETs ---
node_sw1 = Net("SW1")
node_sw2 = Net("SW2")

q1 = MOSFET() 
q2 = MOSFET() 
q3 = MOSFET() 
q4 = MOSFET() 

q1[2] += vin
q1[3] += node_sw1
q2[2] += node_sw1
q2[3] += gnd_sec_1

q3[2] += node_sw1
q3[3] += node_sw2
q4[2] += node_sw2
q4[3] += gnd_sec_2

# Power Inductor
l_pwr = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_pwr[1,2,3,4,5,6] += node_sw1
l_pwr[7,8,9,10,11,12] += node_sw2

# Output
node_sw2 += vout

# Adding Bulk Caps to satisfy "Sync Buck" output cap requirements
c_sw1_bulk = C_film(value="1uF")
c_sw1_bulk[1] += node_sw1
c_sw1_bulk[2] += gnd_sec_1

c_sw2_bulk = C_film(value="1uF")
c_sw2_bulk[1] += node_sw2
c_sw2_bulk[2] += gnd_sec_2

# Gate Network Helper
def add_gate_circuit(drv_pin, mos_gate):
    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7k")
    d_off = D_SOD123()
    drv_pin += r_on[1]
    drv_pin += d_off[1]
    r_on[2] += mos_gate
    d_off[2] += r_off[1]
    r_off[2] += mos_gate

add_gate_circuit(u_drv1[4], q1[1])
add_gate_circuit(u_drv1[6], q2[1])
add_gate_circuit(u_drv2[4], q3[1])
add_gate_circuit(u_drv2[6], q4[1])

ERC()
