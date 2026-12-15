from skidl import *

# Nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_logic = Net("VDD_LOGIC")

# PWM Inputs
pwm_pri_h = Net("PWM_PRI_H")
pwm_pri_l = Net("PWM_PRI_L")
pwm_sec_h = Net("PWM_SEC_H")
pwm_sec_l = Net("PWM_SEC_L")

# Output Ports
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Transformer Ports (Left open for external transformer)
tf_pri_1 = Net("TF_PRI_1")
tf_pri_2 = Net("TF_PRI_2")
tf_sec_1 = Net("TF_SEC_1")
tf_sec_2 = Net("TF_SEC_2")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")
DRIVER = Part("test", "UCC21710", TEMPLATE, footprint="test:UCC21710")
ISO_DC_DC = Part("test", "MGJ2D121505SC", TEMPLATE, footprint="test:MGJ2D121505SC")

# Primary Logic Power
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC
u_buck[6] += u_buck[2] # Boot strap
u_buck[4] += vdd_logic # Simplified feedback for template
c_buck = C_0805(value="10uF")
c_buck[1] += vdd_logic
c_buck[2] += gnd_pri

def create_gate_drive_circuit(pwm_net, vdd_iso, gnd_iso, mosfet):
    # Driver
    drv = DRIVER()
    drv[15] += vdd_logic
    drv[9] += gnd_pri
    drv[14] += vdd_logic # Enable
    drv[10] += pwm_net
    drv[11] += NC
    drv[16] += NC
    drv[2] += NC
    drv[1] += NC
    drv[12] += NC
    drv[13] += NC
    drv[7] += NC
    
    # Isolated Power for this driver
    iso = ISO_DC_DC()
    iso[1] += vdd_logic
    iso[2] += gnd_pri
    iso[7] += vdd_iso
    iso[6] += gnd_iso
    iso[5] += gnd_iso # VEE connected to GND for simple SiC drive
    
    drv[5] += vdd_iso
    drv[8] += gnd_iso
    drv[3] += gnd_iso
    
    # Decoupling
    cd = C_0805(value="100nF")
    cd[1] += vdd_iso
    cd[2] += gnd_iso
    
    # Gate Resistors (Turn-on/off split)
    # OUTH is pin 4, OUTL is pin 6. Using OUTH for simplicity in this helper.
    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7k")
    d_on = D_BAT165()
    d_off = D_BAT165()
    
    drv[4] += r_on[1]
    drv[4] += d_off[1] # Diode for fast off
    
    r_on[2] += mosfet[1]
    r_on[2] += d_on[1] # Diode for fast on
    
    d_on[2] += r_off[1]
    r_off[2] += mosfet[1]
    
    d_off[2] += r_off[1] # Simplified split path
    
    return drv

# --- Primary Side ---
gnd_p_leg1 = Net("GND_P_LEG1")
gnd_p_leg2 = Net("GND_P_LEG2")

# Leg 1
q1 = MOSFET() # High
q2 = MOSFET() # Low
q1[2] += vin
q1[3] += Net("MID_P1")
q2[2] += Net("MID_P1")
q2[3] += gnd_p_leg1

create_gate_drive_circuit(pwm_pri_h, Net("VDD_P1H"), Net("GND_P1H"), q1)
create_gate_drive_circuit(pwm_pri_h, Net("VDD_P1L"), gnd_p_leg1, q2) # Simplified PWM mapping

# Leg 2
q3 = MOSFET()
q4 = MOSFET()
q3[2] += vin
q3[3] += Net("MID_P2")
q4[2] += Net("MID_P2")
q4[3] += gnd_p_leg2

create_gate_drive_circuit(pwm_pri_l, Net("VDD_P2H"), Net("GND_P2H"), q3)
create_gate_drive_circuit(pwm_pri_l, Net("VDD_P2L"), gnd_p_leg2, q4)

# Primary LC Filter and Transformer Connection
c_block = Part("test", "C_film", footprint="test:C_film")
c_block[1] += Net("MID_P1")
c_block[2] += Net("L_IN")

l_ser = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_ser[1,2,3,4,5,6] += Net("L_IN")
l_ser[7,8,9,10,11,12] += tf_pri_1

Net("MID_P2") += tf_pri_2

# --- Secondary Side ---
gnd_s_leg1 = Net("GND_S_LEG1")
gnd_s_leg2 = Net("GND_S_LEG2")

# Leg 3
q5 = MOSFET()
q6 = MOSFET()
q5[2] += vsw_1
q5[3] += Net("MID_S1")
q6[2] += Net("MID_S1")
q6[3] += gnd_s_leg1

create_gate_drive_circuit(pwm_sec_h, Net("VDD_S1H"), Net("GND_S1H"), q5)
create_gate_drive_circuit(pwm_sec_h, Net("VDD_S1L"), gnd_s_leg1, q6)

# Leg 4
q7 = MOSFET()
q8 = MOSFET()
q7[2] += vsw_2
q7[3] += Net("MID_S2")
q8[2] += Net("MID_S2")
q8[3] += gnd_s_leg2

create_gate_drive_circuit(pwm_sec_l, Net("VDD_S2H"), Net("GND_S2H"), q7)
create_gate_drive_circuit(pwm_sec_l, Net("VDD_S2L"), gnd_s_leg2, q8)

# Secondary Transformer Connection
Net("MID_S1") += tf_sec_1
Net("MID_S2") += tf_sec_2

ERC()
