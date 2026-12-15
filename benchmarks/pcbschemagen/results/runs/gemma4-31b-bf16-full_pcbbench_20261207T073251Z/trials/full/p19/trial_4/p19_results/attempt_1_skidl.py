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

# Power rails for drivers
vdd_pri = Net("VDD_PRI") # 12V supply for DC/DCs
vdd_sec_1 = Net("VDD_SEC_1")
vee_sec_1 = Net("VEE_SEC_1")
vdd_sec_2 = Net("VDD_SEC_2")
vee_sec_2 = Net("VEE_SEC_2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")

# --- Power Supply for Gate Drivers ---
# Buck regulator to create VDD_PRI from VIN (Simplified for logic)
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += vdd_pri
u_buck[5] += NC
u_buck[4] += vdd_pri # Simplified feedback
u_buck[6] += vdd_pri # Bootstrap internal
c_buck_dec = C_0805(value="100nF")
c_buck_dec[1] += vdd_pri
c_buck_dec[2] += gnd_pri

# Isolated DC/DCs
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

# --- Gate Driver 1 (Half-Bridge 1) ---
u_drv1 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv1[15] += vdd_pri
u_drv1[9] += gnd_pri
u_drv1[3] += gnd_pri
u_drv1[14] += vdd_pri # Enable
u_drv1[10] += pwm_1h
u_drv1[11] += pwm_1l
u_drv1[5] += vdd_sec_1
u_drv1[8] += vee_sec_1
u_drv1[1] += NC
u_drv1[2] += NC
u_drv1[7] += NC
u_drv1[12] += NC
u_drv1[13] += NC
u_drv1[16] += NC

# Decoupling for Driver 1
c_drv1_vdd = C_0805(value="100nF")
c_drv1_vdd[1] += vdd_sec_1
c_drv1_vdd[2] += gnd_sec_1

# --- Gate Driver 2 (Half-Bridge 2) ---
u_drv2 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv2[15] += vdd_pri
u_drv2[9] += gnd_pri
u_drv2[3] += gnd_pri
u_drv2[14] += vdd_pri # Enable
u_drv2[10] += pwm_2h
u_drv2[11] += pwm_2l
u_drv2[5] += vdd_sec_2
u_drv2[8] += vee_sec_2
u_drv2[1] += NC
u_drv2[2] += NC
u_drv2[7] += NC
u_drv2[12] += NC
u_drv2[13] += NC
u_drv2[16] += NC

# Decoupling for Driver 2
c_drv2_vdd = C_0805(value="100nF")
c_drv2_vdd[1] += vdd_sec_2
c_drv2_vdd[2] += gnd_sec_2

# --- MOSFETs and Gate Networks ---
# Power Nodes
node_sw1 = Net("SW1")
node_sw2 = Net("SW2")

q1 = MOSFET() # HB1 High
q2 = MOSFET() # HB1 Low
q3 = MOSFET() # HB2 High
q4 = MOSFET() # HB2 Low

# Power Path
q1[2] += vin
q1[3] += node_sw1
q2[2] += node_sw1
q2[3] += gnd_sec_1

q3[2] += node_sw1 # Inductor connection implied by node_sw1
q3[3] += node_sw2
q4[2] += node_sw2
q4[3] += gnd_sec_2

# Inductor
l_power = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_power[1,2,3,4,5,6] += node_sw1
l_power[7,8,9,10,11,12] += node_sw2

# Output
q3[3] += vout # High side of HB2 connects to VOUT

# Gate networks helper
def add_gate_circuit(drv_pin, mos_gate):
    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7k")
    d_off = D_SOD123()
    
    drv_pin += r_on[1]
    drv_pin += d_off[1]
    
    r_on[2] += mos_gate
    d_off[2] += r_off[1]
    r_off[2] += mos_gate

add_gate_circuit(u_drv1[4], q1[1]) # HB1 High
add_gate_circuit(u_drv1[6], q2[1]) # HB1 Low
add_gate_circuit(u_drv2[4], q3[1]) # HB2 High
add_gate_circuit(u_drv2[6], q4[1]) # HB2 Low

# Final Grounding for power stage (Assuming common return for buck-boost)
gnd_sec_1 += gnd_sec_2 # In a 4-switch buck-boost, the low-side sources are usually tied

ERC()
