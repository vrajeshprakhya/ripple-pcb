from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
vcc_12v = Net("VCC_12V")
gnd_pri = Net("GND_PRI")

# Input PWMs
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Power Nodes
sw1 = Net("SW1") # Node between Q1, Q2 and Inductor
sw2 = Net("SW2") # Node between Q3, Q4 and Inductor

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")

# --- Auxiliary Power (VIN to 12V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += vcc_12v
u_buck[5] += NC
u_buck[4] += R_0805(value="10k")[1] # Simple FB divider
R_0805(value="10k")[1] += u_buck[4] # Simplified for example
# Decoupling
c_buck = C_0805(value="100nF")
c_buck[1] += vcc_12v
c_buck[2] += gnd_pri

# --- Leg 1: Driver and Power ---
# Isolated DC/DC for Leg 1
iso1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso1[1] += vcc_12v
iso1[2] += gnd_pri
gnd_sec1 = Net("GND_SEC1")
vdd_sec1 = Net("VDD_SEC1")
vee_sec1 = Net("VEE_SEC1")
iso1[7] += vdd_sec1
iso1[6] += gnd_sec1
iso1[5] += vee_sec1

# Driver 1
drv1 = Part("test", "UCC21710", footprint="test:UCC21710")
drv1[15] += vcc_12v
drv1[9] += gnd_pri
drv1[3] += gnd_pri # COM
drv1[5] += vdd_sec1
drv1[8] += vee_sec1
drv1[10] += pwm_1h
drv1[11] += pwm_1l
drv1[14] += vcc_12v # Enable
drv1[1] += NC
drv1[2] += NC
drv1[7] += NC
drv1[12] += NC
drv1[13] += NC
drv1[16] += NC
# Decoupling for Driver 1
c_drv1_vcc = C_0805(value="100nF")
c_drv1_vcc[1] += vcc_12v
c_drv1_vcc[2] += gnd_pri
c_drv1_vdd = C_0805(value="100nF")
c_drv1_vdd[1] += vdd_sec1
c_drv1_vdd[2] += gnd_sec1

# MOSFETs Leg 1
q1 = MOSFET() # High
q2 = MOSFET() # Low
q1[2] += vin
q1[3] += sw1
q2[2] += sw1
q2[3] += gnd_sec1

# Gate Drive Circuitry Leg 1 (Separate On/Off)
def add_gate_drive(drv_pin, q_gate):
    # Turn-on path
    r_on = R_0805(value="10")
    d_on = D_BAT165()
    # Turn-off path
    r_off = R_0805(value="47")
    d_off = D_BAT165()
    
    drv_pin += r_on[1]
    drv_pin += d_off[1]
    r_on[2] += q_gate
    d_off[2] += q_gate
    
    drv_pin += r_off[1]
    drv_pin += d_on[1]
    r_off[2] += q_gate
    d_on[2] += q_gate

add_gate_drive(drv1[4], q1[1])
add_gate_drive(drv1[6], q2[1])

# --- Leg 2: Driver and Power ---
# Isolated DC/DC for Leg 2
iso2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso2[1] += vcc_12v
iso2[2] += gnd_pri
gnd_sec2 = Net("GND_SEC2")
vdd_sec2 = Net("VDD_SEC2")
vee_sec2 = Net("VEE_SEC2")
iso2[7] += vdd_sec2
iso2[6] += gnd_sec2
iso2[5] += vee_sec2

# Driver 2
drv2 = Part("test", "UCC21710", footprint="test:UCC21710")
drv2[15] += vcc_12v
drv2[9] += gnd_pri
drv2[3] += gnd_pri
drv2[5] += vdd_sec2
drv2[8] += vee_sec2
drv2[10] += pwm_2h
drv2[11] += pwm_2l
drv2[14] += vcc_12v
drv2[1] += NC
drv2[2] += NC
drv2[7] += NC
drv2[12] += NC
drv2[13] += NC
drv2[16] += NC
# Decoupling for Driver 2
c_drv2_vcc = C_0805(value="100nF")
c_drv2_vcc[1] += vcc_12v
c_drv2_vcc[2] += gnd_pri
c_drv2_vdd = C_0805(value="100nF")
c_drv2_vdd[1] += vdd_sec2
c_drv2_vdd[2] += gnd_sec2

# MOSFETs Leg 2
q3 = MOSFET() # High
q4 = MOSFET() # Low
q3[2] += vout
q3[3] += sw2
q4[2] += sw2
q4[3] += gnd_sec2

add_gate_drive(drv2[4], q3[1])
add_gate_drive(drv2[6], q4[1])

# --- Power Inductor and Output ---
l_main = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_main[1,2,3,4,5,6] += sw1
l_main[7,8,9,10,11,12] += sw2

# Output Filter
c_out = C_0805(value="100uF")
c_out[1] += vout
c_out[2] += gnd_sec2

ERC()
