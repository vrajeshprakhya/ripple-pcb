from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd_pri = Net("GND_PRI")
vcc_logic = Net("VCC_LOGIC")

# PWM Inputs
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Power Stage Nets
sw1 = Net("SW1") # Node between Q1, Q2, and Inductor
sw2 = Net("SW2") # Node between Q3, Q4, and Inductor
inductor_mid = Net("IND_MID")

# Isolation Domains
gnd_sec1 = Net("GND_SEC1")
vdd_sec1 = Net("VDD_SEC1")
vee_sec1 = Net("VEE_SEC1")

gnd_sec2 = Net("GND_SEC2")
vdd_sec2 = Net("VDD_SEC2")
vee_sec2 = Net("VEE_SEC2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")

# --- Logic Power Supply ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += vcc_logic
u_buck[5] += NC
u_buck[6] += vcc_logic # Boot strap for internal
u_buck[4] += R_0805(value="10k")[1]
R_0805(value="10k")[2] += gnd_pri # Simple FB divider for 1.2V approx

# Decoupling for Buck
c_buck_in = C_0805(value="10uF")
c_buck_in[1] += vin
c_buck_in[2] += gnd_pri
c_buck_out = C_0805(value="100nF")
c_buck_out[1] += vcc_logic
c_buck_out[2] += gnd_pri

# --- Isolated Power Supplies ---
# DC/DC for Half-Bridge 1
iso1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso1[1] += vcc_logic
iso1[2] += gnd_pri
iso1[7] += vdd_sec1
iso1[6] += gnd_sec1
iso1[5] += vee_sec1

# DC/DC for Half-Bridge 2
iso2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso2[1] += vcc_logic
iso2[2] += gnd_pri
iso2[7] += vdd_sec2
iso2[6] += gnd_sec2
iso2[5] += vee_sec2

# --- Gate Drivers ---
# Driver 1 (Controls Q1, Q2)
drv1 = Part("test", "UCC21710", footprint="test:UCC21710")
drv1[15] += vcc_logic
drv1[9] += gnd_pri
drv1[14] += vcc_logic # Enable
drv1[10] += pwm_1h
drv1[11] += pwm_1l
drv1[5] += vdd_sec1
drv1[8] += vee_sec1
drv1[3] += gnd_sec1
drv1[1, 2, 7, 12, 13, 16] += NC

# Driver 2 (Controls Q3, Q4)
drv2 = Part("test", "UCC21710", footprint="test:UCC21710")
drv2[15] += vcc_logic
drv2[9] += gnd_pri
drv2[14] += vcc_logic # Enable
drv2[10] += pwm_2h
drv2[11] += pwm_2l
drv2[5] += vdd_sec2
drv2[8] += vee_sec2
drv2[3] += gnd_sec2
drv2[1, 2, 7, 12, 13, 16] += NC

# Decoupling for Drivers
c_drv1 = C_0805(value="100nF")
c_drv1[1] += vdd_sec1
c_drv1[2] += gnd_sec1
c_drv2 = C_0805(value="100nF")
c_drv2[1] += vdd_sec2
c_drv2[2] += gnd_sec2

# --- Power Stage ---
# MOSFETs
q1 = MOSFET() # HB1 High
q2 = MOSFET() # HB1 Low
q3 = MOSFET() # HB2 High
q4 = MOSFET() # HB2 Low

# HB1 Connections
q1[2] += vin
q1[3] += sw1
q2[2] += sw1
q2[3] += gnd_sec1

# HB2 Connections
q3[2] += vout
q3[3] += sw2
q4[2] += sw2
q4[3] += gnd_sec2

# Inductor
l_main = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_main[1,2,3,4,5,6] += sw1
l_main[7,8,9,10,11,12] += sw2

# --- Gate Drive Circuits (Turn-on/off speed control) ---
def add_gate_drive(drv_pin, q_gate):
    # Turn-on path: Driver -> Ron -> Gate; Diode bypasses Ron for turn-off
    ron = R_0805(value="10k")
    doff = D_SOD123()
    # Turn-off path: Driver -> Roff -> Gate; Diode bypasses Roff for turn-on
    roff = R_0805(value="4.7k")
    don = D_SOD123()
    
    # Ron branch
    drv_pin += ron[1]
    ron[2] += q_gate
    doff[1] += q_gate # Anode to gate
    doff[2] += drv_pin # Cathode to driver
    
    # Roff branch
    drv_pin += roff[1]
    roff[2] += q_gate
    don[1] += drv_pin # Anode to driver
    don[2] += q_gate # Cathode to gate

add_gate_drive(drv1[4], q1[1]) # Q1 High
add_gate_drive(drv1[6], q2[1]) # Q2 Low
add_gate_drive(drv2[4], q3[1]) # Q3 High
add_gate_drive(drv2[6], q4[1]) # Q4 Low

# Output Capacitor
c_out = Part("test", "C_film", footprint="test:C_film")
c_out[1] += vout
c_out[2] += gnd_sec2

ERC()
