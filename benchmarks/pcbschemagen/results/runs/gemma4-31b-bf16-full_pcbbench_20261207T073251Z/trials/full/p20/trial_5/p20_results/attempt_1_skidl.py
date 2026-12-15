from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")

# Control Inputs
pwm_pri_h = Net("PWM_PRI_H")
pwm_pri_l = Net("PWM_PRI_L")
pwm_sec_h = Net("PWM_SEC_H")
pwm_sec_l = Net("PWM_SEC_L")

# Output Ports
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Transformer Ports (Left open for transformer)
trans_p1 = Net("TRANS_P1")
trans_p2 = Net("TRANS_P2")
trans_s1 = Net("TRANS_S1")
trans_s2 = Net("TRANS_S2")

# Power Rails for Drivers
vdd_logic = Net("VDD_LOGIC") # 12V supply for primary side logic

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123") # Using SOD123 for gate diodes
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")
DRIVER = Part("test", "UCC21710", TEMPLATE, footprint="test:UCC21710")
DCDC = Part("test", "MGJ2D121505SC", TEMPLATE, footprint="test:MGJ2D121505SC")

# --- Helper Function for Gate Drive Circuit ---
def add_gate_drive(driver_pin, mosfet, gnd_iso):
    # r_on: turn-on, r_off: turn-off
    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7k")
    d_on = D_SOD123()
    d_off = D_SOD123()
    
    # Driver output to resistors
    driver_pin += r_on[1]
    driver_pin += d_off[1]
    
    # Resistors to Gate
    r_on[2] += mosfet[1]
    d_off[2] += mosfet[1]
    
    # Turn-off path
    mosfet[1] += r_off[1]
    r_off[2] += d_on[1]
    d_on[2] += driver_pin

# --- Primary Side Bridge ---
# Leg 1
q1 = MOSFET()
q2 = MOSFET()
u_p1 = DRIVER()
iso_p1 = DCDC()

# Power Path Leg 1
vin += q1[2]
q1[3] += q2[2]
q2[3] += gnd_pri

# DC Block and Inductor
c_block = Part("test", "C_film", value="1uF", footprint="test:C_film")
l_series = Part("test", "Inductor_power", footprint="test:Inductor_power")

q1[3] += c_block[1]
c_block[2] += l_series[1] # Pin 1-6 are same net
l_series[7] += trans_p1    # Pin 7-12 are same net

# Driver P1
u_p1[15] += vdd_logic
u_p1[9] += gnd_pri
u_p1[14] += vdd_logic # Enable
u_p1[10] += pwm_pri_h
u_p1[11] += pwm_pri_l
u_p1[3] += Net("GND_P_LEG1")
u_p1[8] += Net("GND_P_LEG1")

# Isolated Power P1
iso_p1[1] += vdd_logic
iso_p1[2] += gnd_pri
iso_p1[7] += u_p1[5] # VDD
iso_p1[6] += Net("GND_P_LEG1") # 0V
iso_p1[5] += u_p1[8] # VEE

# Gate Connections P1
add_gate_drive(u_p1[4], q1, Net("GND_P_LEG1"))
add_gate_drive(u_p1[6], q2, Net("GND_P_LEG1"))
q1[3] += Net("GND_P_LEG1") # Source of HS is not GND, but driver COM is relative to LS source
q2[3] += Net("GND_P_LEG1")

# Leg 2
q3 = MOSFET()
q4 = MOSFET()
u_p2 = DRIVER()
iso_p2 = DCDC()

vin += q3[2]
q3[3] += q4[2]
q4[3] += gnd_pri
q3[3] += trans_p2

u_p2[15] += vdd_logic
u_p2[9] += gnd_pri
u_p2[14] += vdd_logic
u_p2[10] += pwm_pri_h
u_p2[11] += pwm_pri_l
u_p2[3] += Net("GND_P_LEG2")
u_p2[8] += Net("GND_P_LEG2")

iso_p2[1] += vdd_logic
iso_p2[2] += gnd_pri
iso_p2[7] += u_p2[5]
iso_p2[6] += Net("GND_P_LEG2")
iso_p2[5] += u_p2[8]

add_gate_drive(u_p2[4], q3, Net("GND_P_LEG2"))
add_gate_drive(u_p2[6], q4, Net("GND_P_LEG2"))
q4[3] += Net("GND_P_LEG2")

# --- Secondary Side Bridge ---
# Leg 3
q5 = MOSFET()
q6 = MOSFET()
u_s1 = DRIVER()
iso_s1 = DCDC()

vin += q5[2] # Assuming secondary is also powered by 400V rail for simplicity or separate
q5[3] += q6[2]
q6[3] += Net("GND_S_LEG1")
q5[3] += vsw_1

u_s1[15] += vdd_logic
u_s1[9] += gnd_pri
u_s1[14] += vdd_logic
u_s1[10] += pwm_sec_h
u_s1[11] += pwm_sec_l
u_s1[3] += Net("GND_S_LEG1")
u_s1[8] += Net("GND_S_LEG1")

iso_s1[1] += vdd_logic
iso_s1[2] += gnd_pri
iso_s1[7] += u_s1[5]
iso_s1[6] += Net("GND_S_LEG1")
iso_s1[5] += u_s1[8]

add_gate_drive(u_s1[4], q5, Net("GND_S_LEG1"))
add_gate_drive(u_s1[6], q6, Net("GND_S_LEG1"))
q6[3] += Net("GND_S_LEG1")

# Leg 4
q7 = MOSFET()
q8 = MOSFET()
u_s2 = DRIVER()
iso_s2 = DCDC()

vin += q7[2]
q7[3] += q8[2]
q8[3] += Net("GND_S_LEG2")
q7[3] += vsw_2

u_s2[15] += vdd_logic
u_s2[9] += gnd_pri
u_s2[14] += vdd_logic
u_s2[10] += pwm_sec_h
u_s2[11] += pwm_sec_l
u_s2[3] += Net("GND_S_LEG2")
u_s2[8] += Net("GND_S_LEG2")

iso_s2[1] += vdd_logic
iso_s2[2] += gnd_pri
iso_s2[7] += u_s2[5]
iso_s2[6] += Net("GND_S_LEG2")
iso_s2[5] += u_s2[8]

add_gate_drive(u_s2[4], q7, Net("GND_S_LEG2"))
add_gate_drive(u_s2[6], q8, Net("GND_S_LEG2"))
q8[3] += Net("GND_S_LEG2")

# --- Decoupling and NC ---
# Decoupling for all UCC21710 VCC/VDD
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vdd_logic
c_dec1[2] += gnd_pri

c_dec2 = C_0805(value="100nF")
c_dec2[1] += u_p1[5]
c_dec2[2] += Net("GND_P_LEG1")

c_dec3 = C_0805(value="100nF")
c_dec3[1] += u_p2[5]
c_dec3[2] += Net("GND_P_LEG2")

c_dec4 = C_0805(value="100nF")
c_dec4[1] += u_s1[5]
c_dec4[2] += Net("GND_S_LEG1")

c_dec5 = C_0805(value="100nF")
c_dec5[1] += u_s2[5]
c_dec5[2] += Net("GND_S_LEG2")

# Mark unused pins NC
for u in [u_p1, u_p2, u_s1, u_s2]:
    u[1] += NC  # AIN
    u[2] += NC  # OC
    u[7] += NC  # CLMPI
    u[12] += NC # RDY
    u[13] += NC # FLT
    u[16] += NC # APWM

ERC()
