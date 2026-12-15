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
sw1 = Net("SW1") # Node between Leg 1 and Inductor
sw2 = Net("SW2") # Node between Leg 2 and Inductor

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
u_buck[6] += u_buck[2] # BOOT connected to SW
u_buck[5] += NC        # EN floating defaults to enabled

# Feedback Divider for 12V (Example: Vfb=0.8V, R1=10k, R2=7.3k approx)
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="4.7k")
vcc_12v += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

# Decoupling
c_buck = C_0805(value="100nF")
c_buck[1] += vcc_12v
c_buck[2] += gnd_pri

# --- Leg 1: Driver and Power ---
iso1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso1[1] += vcc_12v
iso1[2] += gnd_pri
gnd_sec1 = Net("GND_SEC1")
vdd_sec1 = Net("VDD_SEC1")
vee_sec1 = Net("VEE_SEC1")
iso1[7] += vdd_sec1
iso1[6] += gnd_sec1
iso1[5] += vee_sec1

drv1 = Part("test", "UCC21710", footprint="test:UCC21710")
drv1[15] += vcc_12v
drv1[9] += gnd_pri
drv1[3] += gnd_pri
drv1[5] += vdd_sec1
drv1[8] += vee_sec1
drv1[10] += pwm_1h
drv1[11] += pwm_1l
drv1[14] += vcc_12v
drv1[1] += NC
drv1[2] += NC
drv1[7] += NC
drv1[12] += NC
drv1[13] += NC
drv1[16] += NC

c_drv1_vcc = C_0805(value="100nF")
c_drv1_vcc[1] += vcc_12v
c_drv1_vcc[2] += gnd_pri
c_drv1_vdd = C_0805(value="100nF")
c_drv1_vdd[1] += vdd_sec1
c_drv1_vdd[2] += gnd_sec1

q1 = MOSFET()
q2 = MOSFET()
q1[2] += vin
q1[3] += sw1
q2[2] += sw1
q2[3] += gnd_sec1

def add_gate_drive(drv_pin, q_gate):
    r_on = R_0805(value="10")
    d_on = D_BAT165()
    r_off = R_0805(value="47")
    d_off = D_BAT165()
    
    # Path 1: Turn-on
    drv_pin += r_on[1]
    r_on[2] += q_gate
    # Path 2: Turn-off
    drv_pin += d_off[1]
    d_off[2] += r_off[1]
    r_off[2] += q_gate
    # Anti-parallel diode for the other direction
    drv_pin += d_on[1]
    d_on[2] += q_gate

add_gate_drive(drv1[4], q1[1])
add_gate_drive(drv1[6], q2[1])

# --- Leg 2: Driver and Power ---
iso2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso2[1] += vcc_12v
iso2[2] += gnd_pri
gnd_sec2 = Net("GND_SEC2")
vdd_sec2 = Net("VDD_SEC2")
vee_sec2 = Net("VEE_SEC2")
iso2[7] += vdd_sec2
iso2[6] += gnd_sec2
iso2[5] += vee_sec2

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

c_drv2_vcc = C_0805(value="100nF")
c_drv2_vcc[1] += vcc_12v
c_drv2_vcc[2] += gnd_pri
c_drv2_vdd = C_0805(value="100nF")
c_drv2_vdd[1] += vdd_sec2
c_drv2_vdd[2] += gnd_sec2

q3 = MOSFET()
q4 = MOSFET()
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

c_out = C_0805(value="100uF")
c_out[1] += vout
c_out[2] += gnd_sec2

ERC()
