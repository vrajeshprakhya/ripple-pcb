from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
gnd_pri = Net("GND_PRI")
gnd_sec1 = Net("GND_SEC1")
gnd_sec2 = Net("GND_SEC2")

# Control Signals
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Power Rails
vcc_pri = Net("VCC_PRI")
vdd1 = Net("VDD1")
vee1 = Net("VEE1")
vdd2 = Net("VDD2")
vee2 = Net("VEE2")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123") # Using D_SOD123 for gate steering

# --- Primary Power Supply (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC
# Simplified buck setup: feedback and boot
c_boot = C_0805(value="100nF")
u_buck[6] += c_boot[1]
c_boot[2] += u_buck[2]
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
u_buck[2] += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri
u_buck[2] += vcc_pri # Using SW as output for simplified logic supply example
c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vcc_pri
c_dec_buck[2] += gnd_pri

# --- Isolated DC/DC Converters ---
iso1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso1[1] += vcc_pri
iso1[2] += gnd_pri
iso1[7] += vdd1
iso1[6] += gnd_sec1
iso1[5] += vee1

iso2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso2[1] += vcc_pri
iso2[2] += gnd_pri
iso2[7] += vdd2
iso2[6] += gnd_sec2
iso2[5] += vee2

# --- Gate Drivers ---
u1 = Part("test", "UCC21710", footprint="test:UCC21710")
u1[15] += vcc_pri
u1[9] += gnd_pri
u1[14] += vcc_pri # Enable
u1[10] += pwm_1h
u1[11] += pwm_1l
u1[5] += vdd1
u1[8] += vee1
u1[3] += gnd_sec1
u1[1] += NC
u1[2] += NC
u1[7] += NC
u1[12] += NC
u1[13] += NC
u1[16] += NC
c_dec_u1 = C_0805(value="100nF")
c_dec_u1[1] += vdd1
c_dec_u1[2] += gnd_sec1

u2 = Part("test", "UCC21710", footprint="test:UCC21710")
u2[15] += vcc_pri
u2[9] += gnd_pri
u2[14] += vcc_pri # Enable
u2[10] += pwm_2h
u2[11] += pwm_2l
u2[5] += vdd2
u2[8] += vee2
u2[3] += gnd_sec2
u2[1] += NC
u2[2] += NC
u2[7] += NC
u2[12] += NC
u2[13] += NC
u2[16] += NC
c_dec_u2 = C_0805(value="100nF")
c_dec_u2[1] += vdd2
c_dec_u2[2] += gnd_sec2

# --- MOSFETs and Gate Resistors ---
# Half Bridge 1
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q1[2] += vin
q1[3] += Net("SW1")
q2[2] += Net("SW1")
q2[3] += gnd_sec1

# Half Bridge 2
q3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q3[2] += vout
q3[3] += Net("SW2")
q4[2] += Net("SW2")
q4[3] += gnd_sec2

# Gate steering function to avoid repetition
def add_gate_drive(drv_pin, mos_gate):
    r_on = R_0805(value="10")
    r_off = R_0805(value="47")
    d_on = D_SOD123()
    d_off = D_SOD123()
    
    drv_pin += r_on[1]
    r_on[2] += mos_gate
    drv_pin += d_on[1]
    d_on[2] += mos_gate
    
    drv_pin += d_off[1]
    d_off[2] += r_off[1]
    r_off[2] += mos_gate

add_gate_drive(u1[4], q1[1]) # OUTH -> Q1
add_gate_drive(u1[6], q2[1]) # OUTL -> Q2
add_gate_drive(u2[4], q3[1]) # OUTH -> Q3
add_gate_drive(u2[6], q4[1]) # OUTL -> Q4

# --- Power Stage Inductor ---
l_main = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_main[1,2,3,4,5,6] += Net("SW1")
l_main[7,8,9,10,11,12] += Net("SW2")

# Output Filter
c_out = Part("test", "C_film", footprint="test:C_film")
c_out[1] += vout
c_out[2] += gnd_sec2

ERC()
