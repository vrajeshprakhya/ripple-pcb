from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_logic = Net("VDD_LOGIC")

# Control Inputs
pwm_pri_h = Net("PWM_PRI_H")
pwm_pri_l = Net("PWM_PRI_L")
pwm_sec_h = Net("PWM_SEC_H")
pwm_sec_l = Net("PWM_SEC_L")

# Output/Interface Ports
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")
trans_p1 = Net("TRANS_P1")
trans_p2 = Net("TRANS_P2")
trans_s1 = Net("TRANS_S1")
trans_s2 = Net("TRANS_S2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")
DRIVER = Part("test", "UCC21710", TEMPLATE, footprint="test:UCC21710")
DCDC = Part("test", "MGJ2D121505SC", TEMPLATE, footprint="test:MGJ2D121505SC")

# --- Helper Function for Gate Drive Circuit ---
def add_gate_drive(driver_pin, mosfet):
    # Separate turn-on (r_on) and turn-off (r_off) paths
    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7k")
    d_on = D_SOD123()
    d_off = D_SOD123()
    
    # Path 1: Driver -> R_on -> Gate
    driver_pin += r_on[1]
    r_on[2] += mosfet[1]
    
    # Path 2: Driver -> D_off -> Gate (Fast turn-off)
    driver_pin += d_off[1]
    d_off[2] += mosfet[1]
    
    # Path 3: Gate -> R_off -> D_on -> Driver (Alternative path)
    mosfet[1] += r_off[1]
    r_off[2] += d_on[1]
    d_on[2] += driver_pin

# --- Primary Side Bridge ---
# Leg 1
q1, q2 = MOSFET(), MOSFET()
u_p1 = DRIVER()
iso_p1 = DCDC()
gnd_p1 = Net("GND_P_LEG1")

vin += q1[2]
q1[3] += q2[2]
q2[3] += gnd_p1

# DC Block and Inductor with parallel pin handling
c_block = Part("test", "C_film", value="1uF", footprint="test:C_film")
l_series = Part("test", "Inductor_power", footprint="test:Inductor_power")
q1[3] += c_block[1]
c_block[2] += l_series[1,2,3,4,5,6] # All Terminal A pins
l_series[7,8,9,10,11,12] += trans_p1 # All Terminal B pins

u_p1[15] += vdd_logic
u_p1[9] += gnd_pri
u_p1[14] += vdd_logic
u_p1[10] += pwm_pri_h
u_p1[11] += pwm_pri_l
u_p1[3] += gnd_p1
u_p1[8] += gnd_p1

iso_p1[1] += vdd_logic
iso_p1[2] += gnd_pri
iso_p1[7] += u_p1[5]
iso_p1[6] += gnd_p1
iso_p1[5] += u_p1[8]

add_gate_drive(u_p1[4], q1)
add_gate_drive(u_p1[6], q2)

# Leg 2
q3, q4 = MOSFET(), MOSFET()
u_p2 = DRIVER()
iso_p2 = DCDC()
gnd_p2 = Net("GND_P_LEG2")

vin += q3[2]
q3[3] += q4[2]
q4[3] += gnd_p2
q3[3] += trans_p2

u_p2[15] += vdd_logic
u_p2[9] += gnd_pri
u_p2[14] += vdd_logic
u_p2[10] += pwm_pri_h
u_p2[11] += pwm_pri_l
u_p2[3] += gnd_p2
u_p2[8] += gnd_p2

iso_p2[1] += vdd_logic
iso_p2[2] += gnd_pri
iso_p2[7] += u_p2[5]
iso_p2[6] += gnd_p2
iso_p2[5] += u_p2[8]

add_gate_drive(u_p2[4], q3)
add_gate_drive(u_p2[6], q4)

# --- Secondary Side Bridge ---
# Leg 3
q5, q6 = MOSFET(), MOSFET()
u_s1 = DRIVER()
iso_s1 = DCDC()
gnd_s1 = Net("GND_S_LEG1")

vin += q5[2]
q5[3] += q6[2]
q6[3] += gnd_s1
q5[3] += trans_s1
q5[3] += vsw_1

u_s1[15] += vdd_logic
u_s1[9] += gnd_pri
u_s1[14] += vdd_logic
u_s1[10] += pwm_sec_h
u_s1[11] += pwm_sec_l
u_s1[3] += gnd_s1
u_s1[8] += gnd_s1

iso_s1[1] += vdd_logic
iso_s1[2] += gnd_pri
iso_s1[7] += u_s1[5]
iso_s1[6] += gnd_s1
iso_s1[5] += u_s1[8]

add_gate_drive(u_s1[4], q5)
add_gate_drive(u_s1[6], q6)

# Leg 4
q7, q8 = MOSFET(), MOSFET()
u_s2 = DRIVER()
iso_s2 = DCDC()
gnd_s2 = Net("GND_S_LEG2")

vin += q7[2]
q7[3] += q8[2]
q8[3] += gnd_s2
q7[3] += trans_s2
q7[3] += vsw_2

u_s2[15] += vdd_logic
u_s2[9] += gnd_pri
u_s2[14] += vdd_logic
u_s2[10] += pwm_sec_h
u_s2[11] += pwm_sec_l
u_s2[3] += gnd_s2
u_s2[8] += gnd_s2

iso_s2[1] += vdd_logic
iso_s2[2] += gnd_pri
iso_s2[7] += u_s2[5]
iso_s2[6] += gnd_s2
iso_s2[5] += u_s2[8]

add_gate_drive(u_s2[4], q7)
add_gate_drive(u_s2[6], q8)

# --- Decoupling and NC ---
C_DEC = C_0805(value="100nF")
# Logic side
C_0805(value="100nF")[1] += vdd_logic
C_0805(value="100nF")[2] += gnd_pri

# Isolated sides
for drv, gnd_iso in [(u_p1, gnd_p1), (u_p2, gnd_p2), (u_s1, gnd_s1), (u_s2, gnd_s2)]:
    c = C_0805(value="100nF")
    c[1] += drv[5]
    c[2] += gnd_iso

for u in [u_p1, u_p2, u_s1, u_s2]:
    u[1, 2, 7, 12, 13, 16] += NC

ERC()
