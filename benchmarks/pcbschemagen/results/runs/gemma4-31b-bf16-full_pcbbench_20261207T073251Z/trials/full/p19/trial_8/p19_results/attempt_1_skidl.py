from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
gnd_pri = Net("GND_PRI")
vdd_logic = Net("VDD_LOGIC") # 12V for DC/DC primary

# Isolation Domains
gnd_sec1 = Net("GND_SEC1")
vdd_sec1 = Net("VDD_SEC1")
vee_sec1 = Net("VEE_SEC1")

gnd_sec2 = Net("GND_SEC2")
vdd_sec2 = Net("VDD_SEC2")
vee_sec2 = Net("VEE_SEC2")

# Inputs
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# 1. Auxiliary Power (VIN -> 12V)
u_reg = Part("test", "TPS54302", footprint="test:TPS54302")
u_reg[3] += vin
u_reg[1] += gnd_pri
u_reg[2] += vdd_logic # Simplified: SW node as output for logic rail
u_reg[5] += NC
u_reg[4] += NC # Feedback loop omitted for brevity in schematic
u_reg[6] += NC
c_reg_in = C_0805(value="10uF")
c_reg_in[1] += vin
c_reg_in[2] += gnd_pri
c_reg_out = C_0805(value="100nF")
c_reg_out[1] += vdd_logic
c_reg_out[2] += gnd_pri

# 2. Isolated Power Supplies for Drivers
iso1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso1[1] += vdd_logic
iso1[2] += gnd_pri
iso1[7] += vdd_sec1
iso1[6] += gnd_sec1
iso1[5] += vee_sec1

iso2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso2[1] += vdd_logic
iso2[2] += gnd_pri
iso2[7] += vdd_sec2
iso2[6] += gnd_sec2
iso2[5] += vee_sec2

# 3. Gate Drivers
u_drv1 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv1[15] += vdd_logic
u_drv1[9] += gnd_pri
u_drv1[14] += vdd_logic # Enable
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

u_drv2 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv2[15] += vdd_logic
u_drv2[9] += gnd_pri
u_drv2[14] += vdd_logic # Enable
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

# Decoupling for drivers
c_d1 = C_0805(value="100nF")
c_d1[1] += vdd_sec1
c_d1[2] += gnd_sec1
c_d2 = C_0805(value="100nF")
c_d2[1] += vdd_sec2
c_d2[2] += gnd_sec2

# 4. Power Stage
# MOSFETs
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# Power Path
vin += q1[2] # Q1 Drain
q1[3] += node_sw1 = Net("SW1")
q2[2] += node_sw1
q2[3] += gnd_sec1

l_main = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_main[1,2,3,4,5,6] += node_sw1
l_main[7,8,9,10,11,12] += node_sw2 = Net("SW2")

q3[2] += vout
q3[3] += node_sw2
q4[2] += node_sw2
q4[3] += gnd_sec2

# 5. Gate Resistor Networks (On/Off separate)
def add_gate_drive(drv_pin, mos_gate, gnd_ref):
    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7")
    d_on = Part("test", "D", footprint="test:D_SOD123")
    d_off = Part("test", "D", footprint="test:D_SOD123")
    
    drv_pin += r_on[1]
    r_on[2] += mos_gate
    
    drv_pin += d_on[1] # Anode
    d_on[2] += r_off[1] # Cathode
    r_off[2] += mos_gate
    
    # Note: In a real circuit, diodes are placed to bypass resistors 
    # based on current direction. This is a simplified representation.

add_gate_drive(u_drv1[4], q1[1], gnd_sec1) # OUTH -> Q1
add_gate_drive(u_drv1[6], q2[1], gnd_sec1) # OUTL -> Q2
add_gate_drive(u_drv2[4], q3[1], gnd_sec2) # OUTH -> Q3
add_gate_drive(u_drv2[6], q4[1], gnd_sec2) # OUTL -> Q4

# Bulk Caps
c_vin = C_film(value="1uF")
c_vin[1] += vin
c_vin[2] += gnd_pri

c_vout = C_film(value="1uF")
c_vout[1] += vout
c_vout[2] += gnd_sec2

ERC()
