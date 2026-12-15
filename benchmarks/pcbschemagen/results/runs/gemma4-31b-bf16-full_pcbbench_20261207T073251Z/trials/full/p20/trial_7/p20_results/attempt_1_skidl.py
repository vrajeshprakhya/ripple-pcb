from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
pwm_pri_h = Net("PWM_PRI_H")
pwm_pri_l = Net("PWM_PRI_L")
pwm_sec_h = Net("PWM_SEC_H")
pwm_sec_l = Net("PWM_SEC_L")

# Output Nets
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Power Rails for Drivers
vdd_logic = Net("VDD_LOGIC") # Assume 3.3V or 5V provided to VCC
# Isolated rails will be created per bridge leg

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
MOSFET = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
DRIVER = Part("test", "UCC21710", footprint="test:UCC21710")
ISO_DC_DC = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")

# --- Helper for Gate Drive Circuit ---
def add_gate_drive(driver_pin, mosfet_gate, vdd_iso, gnd_iso):
    # Separate turn-on and turn-off resistors
    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7k")
    d_on = D_SOD123()
    d_off = D_SOD123()
    
    # Driver -> R_on -> Gate
    driver_pin += r_on[1]
    r_on[2] += mosfet_gate
    # Driver -> D_on -> R_off -> Gate (Simplified for turn-off path)
    driver_pin += d_on[1] # Anode to driver (off path)
    d_on[2] += r_off[1]
    r_off[2] += mosfet_gate
    # Anti-parallel diode for turn-on
    mosfet_gate += d_off[1]
    d_off[2] += driver_pin

# --- Primary Side ---
# Bridge Leg 1 (Primary)
gnd_p1 = Net("GND_P1")
vdd_p1 = Net("VDD_P1")
vee_p1 = Net("VEE_P1")

iso_p1 = ISO_DC_DC()
iso_p1[1] += vdd_logic
iso_p1[2] += gnd_pri
iso_p1[7] += vdd_p1
iso_p1[6] += gnd_p1
iso_p1[5] += vee_p1

u_pri1 = DRIVER()
u_pri1[15] += vdd_logic
u_pri1[9] += gnd_pri
u_pri1[10] += pwm_pri_h
u_pri1[11] += pwm_pri_l
u_pri1[14] += vdd_logic # Enable
u_pri1[5] += vdd_p1
u_pri1[3] += gnd_p1
u_pri1[8] += vee_p1
C_0805(value="100nF")[1] += vdd_p1
C_0805(value="100nF")[2] += gnd_p1

q_p1_h = MOSFET()
q_p1_l = MOSFET()
q_p1_h[2] += vin
q_p1_h[3] += Net("P_MID1")
q_p1_l[2] += Net("P_MID1")
q_p1_l[3] += gnd_p1
add_gate_drive(u_pri1[4], q_p1_h[1], vdd_p1, gnd_p1)
add_gate_drive(u_pri1[6], q_p1_l[1], vdd_p1, gnd_p1)

# Bridge Leg 2 (Primary)
gnd_p2 = Net("GND_P2")
vdd_p2 = Net("VDD_P2")
vee_p2 = Net("VEE_P2")

iso_p2 = ISO_DC_DC()
iso_p2[1] += vdd_logic
iso_p2[2] += gnd_pri
iso_p2[7] += vdd_p2
iso_p2[6] += gnd_p2
iso_p2[5] += vee_p2

u_pri2 = DRIVER()
u_pri2[15] += vdd_logic
u_pri2[9] += gnd_pri
u_pri2[10] += pwm_pri_h
u_pri2[11] += pwm_pri_l
u_pri2[14] += vdd_logic
u_pri2[5] += vdd_p2
u_pri2[3] += gnd_p2
u_pri2[8] += vee_p2
C_0805(value="100nF")[1] += vdd_p2
C_0805(value="100nF")[2] += gnd_p2

q_p2_h = MOSFET()
q_p2_l = MOSFET()
q_p2_h[2] += vin
q_p2_h[3] += Net("P_MID2")
q_p2_l[2] += Net("P_MID2")
q_p2_l[3] += gnd_p2
add_gate_drive(u_pri2[4], q_p2_h[1], vdd_p2, gnd_p2)
add_gate_drive(u_pri2[6], q_p2_l[1], vdd_p2, gnd_p2)

# Primary Coupling: Leg 1 Mid -> Cap -> Inductor -> Transformer
c_block = Part("test", "C_film", value="1uF", footprint="test:C_film")
l_series = Part("test", "Inductor_power", footprint="test:Inductor_power")
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")

Net("P_MID1") += c_block[1]
c_block[2] += l_series[1,2,3,4,5,6]
l_series[7,8,9,10,11,12] += xfmr[1,2,3]
Net("P_MID2") += xfmr[4,5,6]

# --- Secondary Side ---
# Bridge Leg 1 (Secondary)
gnd_s1 = Net("GND_S1")
vdd_s1 = Net("VDD_S1")
vee_s1 = Net("VEE_S1")

iso_s1 = ISO_DC_DC()
iso_s1[1] += vdd_logic
iso_s1[2] += gnd_pri
iso_s1[7] += vdd_s1
iso_s1[6] += gnd_s1
iso_s1[5] += vee_s1

u_sec1 = DRIVER()
u_sec1[15] += vdd_logic
u_sec1[9] += gnd_pri
u_sec1[10] += pwm_sec_h
u_sec1[11] += pwm_sec_l
u_sec1[14] += vdd_logic
u_sec1[5] += vdd_s1
u_sec1[3] += gnd_s1
u_sec1[8] += vee_s1
C_0805(value="100nF")[1] += vdd_s1
C_0805(value="100nF")[2] += gnd_s1

q_s1_h = MOSFET()
q_s1_l = MOSFET()
q_s1_h[2] += xfmr[7,8,9]
q_s1_h[3] += Net("S_MID1")
q_s1_l[2] += Net("S_MID1")
q_s1_l[3] += gnd_s1
add_gate_drive(u_sec1[4], q_s1_h[1], vdd_s1, gnd_s1)
add_gate_drive(u_sec1[6], q_s1_l[1], vdd_s1, gnd_s1)

# Bridge Leg 2 (Secondary)
gnd_s2 = Net("GND_S2")
vdd_s2 = Net("VDD_S2")
vee_s2 = Net("VEE_S2")

iso_s2 = ISO_DC_DC()
iso_s2[1] += vdd_logic
iso_s2[2] += gnd_pri
iso_s2[7] += vdd_s2
iso_s2[6] += gnd_s2
iso_s2[5] += vee_s2

u_sec2 = DRIVER()
u_sec2[15] += vdd_logic
u_sec2[9] += gnd_pri
u_sec2[10] += pwm_sec_h
u_sec2[11] += pwm_sec_l
u_sec2[14] += vdd_logic
u_sec2[5] += vdd_s2
u_sec2[3] += gnd_s2
u_sec2[8] += vee_s2
C_0805(value="100nF")[1] += vdd_s2
C_0805(value="100nF")[2] += gnd_s2

q_s2_h = MOSFET()
q_s2_l = MOSFET()
q_s2_h[2] += xfmr[10,11,12]
q_s2_h[3] += Net("S_MID2")
q_s2_l[2] += Net("S_MID2")
q_s2_l[3] += gnd_s2
add_gate_drive(u_sec2[4], q_s2_h[1], vdd_s2, gnd_s2)
add_gate_drive(u_sec2[6], q_s2_l[1], vdd_s2, gnd_s2)

# Output connections
vsw_1 += Net("S_MID1")
vsw_2 += Net("S_MID2")

# Unused pins
for drv in [u_pri1, u_pri2, u_sec1, u_sec2]:
    drv[1] += NC # AIN
    drv[2] += NC # OC
    drv[7] += NC # CLMPI
    drv[12] += NC # RDY
    drv[13] += NC # FLT
    drv[16] += NC # APWM

ERC()
