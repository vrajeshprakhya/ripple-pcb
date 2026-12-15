from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Power Rails
vcc_pri = Net("VCC_PRI") # 12V from TPS54302
gnd_pri = Net("GND_PRI")

# Isolated Rails for Bridge 1
vdd_sec1 = Net("VDD_SEC1")
vee_sec1 = Net("VEE_SEC1")
gnd_sec1 = Net("GND_SEC1")

# Isolated Rails for Bridge 2
vdd_sec2 = Net("VDD_SEC2")
vee_sec2 = Net("VEE_SEC2")
gnd_sec2 = Net("GND_SEC2")

# Power Nodes
sw1 = Net("SW1")
sw2 = Net("SW2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123") # Using SOD123 for gate diodes
L_PWR = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")

# --- Primary Power Supply (VIN -> 12V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += vcc_pri
u_buck[5] += NC # EN floating
u_buck[6] += vcc_pri # Simple boot strap
u_buck[4] += vcc_pri # Feedback simplified for example
c_buck_in = C_0805(value="10uF")
c_buck_in[1] += vin
c_buck_in[2] += gnd_pri
c_buck_out = C_0805(value="100uF")
c_buck_out[1] += vcc_pri
c_buck_out[2] += gnd_pri
c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vcc_pri
c_dec_buck[2] += gnd_pri

# --- Isolated DC/DCs ---
iso1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso1[1] += vcc_pri
iso1[2] += gnd_pri
iso1[7] += vdd_sec1
iso1[6] += gnd_sec1
iso1[5] += vee_sec1

iso2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso2[1] += vcc_pri
iso2[2] += gnd_pri
iso2[7] += vdd_sec2
iso2[6] += gnd_sec2
iso2[5] += vee_sec2

# --- Gate Drivers ---
u_drv1 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv1[15] += vcc_pri
u_drv1[9] += gnd_pri
u_drv1[14] += vcc_pri # Enable
u_drv1[10] += pwm_1h
u_drv1[11] += pwm_1l
u_drv1[5] += vdd_sec1
u_drv1[8] += vee_sec1
u_drv1[3] += gnd_sec1
u_drv1[1] += NC
u_drv1[2] += NC
u_drv1[7] += NC
u_drv1[12] += NC
u_drv1[13] += NC
u_drv1[16] += NC
c_dec_drv1 = C_0805(value="100nF")
c_dec_drv1[1] += vdd_sec1
c_dec_drv1[2] += gnd_sec1

u_drv2 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv2[15] += vcc_pri
u_drv2[9] += gnd_pri
u_drv2[14] += vcc_pri
u_drv2[10] += pwm_2h
u_drv2[11] += pwm_2l
u_drv2[5] += vdd_sec2
u_drv2[8] += vee_sec2
u_drv2[3] += gnd_sec2
u_drv2[1] += NC
u_drv2[2] += NC
u_drv2[7] += NC
u_drv2[12] += NC
u_drv2[13] += NC
u_drv2[16] += NC
c_dec_drv2 = C_0805(value="100nF")
c_dec_drv2[1] += vdd_sec2
c_dec_drv2[2] += gnd_sec2

# --- MOSFETs and Gate Networks ---
def create_gate_circuit(drv_pin, mos_gate):
    r_on = R_0805(value="10")
    r_off = R_0805(value="10")
    d_off = D_SOD123()
    
    drv_pin += r_on[1]
    r_on[2] += mos_gate
    
    drv_pin += d_off[1] # Anode to driver
    d_off[2] += r_off[1]
    r_off[2] += mos_gate

q1 = MOSFET() # High Side 1
q2 = MOSFET() # Low Side 1
q3 = MOSFET() # High Side 2
q4 = MOSFET() # Low Side 2

create_gate_circuit(u_drv1[4], q1[1])
create_gate_circuit(u_drv1[6], q2[1])
create_gate_circuit(u_drv2[4], q3[1])
create_gate_circuit(u_drv2[6], q4[1])

# --- Power Path Connections ---
# Bridge 1
q1[2] += vin
q1[3] += sw1
q2[2] += sw1
q2[3] += gnd_sec1 # Bridge 1 reference
gnd_sec1 += gnd_pri # In a buck-boost, the low side of the first bridge is usually GND

# Inductor
l_main = L_PWR()
l_main[1,2,3,4,5,6] += sw1
l_main[7,8,9,10,11,12] += sw2

# Bridge 2
q3[2] += vout
q3[3] += sw2
q4[2] += sw2
q4[3] += gnd_sec2
gnd_sec2 += gnd_pri # Bridge 2 low side also referenced to GND

ERC()
