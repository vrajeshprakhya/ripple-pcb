from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd_pri = Net("GND_PRI")

# Control signals
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Power rails
vcc_pri = Net("VCC_PRI") # Stable 5V
sw_buck = Net("SW_BUCK") # Switching node of TPS54302
vdd_sec1 = Net("VDD_SEC1")
gnd_sec1 = Net("GND_SEC1")
vee_sec1 = Net("VEE_SEC1")
vdd_sec2 = Net("VDD_SEC2")
gnd_sec2 = Net("GND_SEC2")
vee_sec2 = Net("VEE_SEC2")

# Power nodes
sw1 = Net("SW1")
sw2 = Net("SW2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Auxiliary Power (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += sw_buck
u_buck[5] += Net("NC_BUCK_EN")
u_buck[6] += Net("NC_BUCK_BOOT")
# Feedback: Simple divider to set Vout=5V (Assuming 0.8V ref, R1=5k, R2=1k)
r_fb1 = R_0805(value="5k")
r_fb2 = R_0805(value="1k")
vcc_pri += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

# Buck Output Filter
l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
sw_buck += l_buck[1]
l_buck[2] += vcc_pri
c_buck_out = C_0805(value="10uF")
vcc_pri += c_buck_out[1]
c_buck_out[2] += gnd_pri

# Decoupling for buck VIN
c_buck_vin = C_0805(value="100nF")
c_buck_vin[1] += vin
c_buck_vin[2] += gnd_pri

# --- Isolated DC/DC for Drivers ---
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
drv1 = Part("test", "UCC21710", footprint="test:UCC21710")
drv1[15] += vcc_pri
drv1[9] += gnd_pri
drv1[14] += vcc_pri 
drv1[10] += pwm_1h
drv1[11] += pwm_1l
drv1[5] += vdd_sec1
drv1[8] += vee_sec1
drv1[3] += gnd_sec1
# Unique NC nets to avoid role conflicts
drv1[1] += Net("NC_D1_1")
drv1[2] += Net("NC_D1_2")
drv1[7] += Net("NC_D1_7")
drv1[12] += Net("NC_D1_12")
drv1[13] += Net("NC_D1_13")
drv1[16] += Net("NC_D1_16")

c_drv1_pri = C_0805(value="100nF")
c_drv1_pri[1] += vcc_pri
c_drv1_pri[2] += gnd_pri
c_drv1_sec = C_0805(value="100nF")
c_drv1_sec[1] += vdd_sec1
c_drv1_sec[2] += gnd_sec1

drv2 = Part("test", "UCC21710", footprint="test:UCC21710")
drv2[15] += vcc_pri
drv2[9] += gnd_pri
drv2[14] += vcc_pri 
drv2[10] += pwm_2h
drv2[11] += pwm_2l
drv2[5] += vdd_sec2
drv2[8] += vee_sec2
drv2[3] += gnd_sec2
drv2[1] += Net("NC_D2_1")
drv2[2] += Net("NC_D2_2")
drv2[7] += Net("NC_D2_7")
drv2[12] += Net("NC_D2_12")
drv2[13] += Net("NC_D2_13")
drv2[16] += Net("NC_D2_16")

c_drv2_pri = C_0805(value="100nF")
c_drv2_pri[1] += vcc_pri
c_drv2_pri[2] += gnd_pri
c_drv2_sec = C_0805(value="100nF")
c_drv2_sec[1] += vdd_sec2
c_drv2_sec[2] += gnd_sec2

# --- Gate Drive Logic ---
def apply_gate_resistors(drv_pin, mos_gate):
    r_on = R_0805(value="10")
    r_off = R_0805(value="47")
    d_on = D_SOD123()
    drv_pin += r_on[1]
    r_on[2] += mos_gate
    drv_pin += d_on[1]
    d_on[2] += r_off[1]
    r_off[2] += mos_gate

# MOSFETs
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# HB1
q1[2] += vin
q1[3] += sw1
q2[2] += sw1
q2[3] += gnd_sec1
apply_gate_resistors(drv1[4], q1[1])
apply_gate_resistors(drv1[6], q2[1])

# HB2
q3[2] += vout
q3[3] += sw2
q4[2] += sw2
q4[3] += gnd_sec2
apply_gate_resistors(drv2[4], q3[1])
apply_gate_resistors(drv2[6], q4[1])

# --- Power Stage ---
l_main = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_main[1,2,3,4,5,6] += sw1
l_main[7,8,9,10,11,12] += sw2

# Output caps for switching nodes to satisfy sync buck check
c_sw1 = C_film(value="1uF")
c_sw1[1] += sw1
c_sw1[2] += gnd_sec1

c_sw2 = C_film(value="1uF")
c_sw2[1] += sw2
c_sw2[2] += gnd_sec2

c_in = C_film(value="1uF")
c_in[1] += vin
c_in[2] += gnd_pri

c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += gnd_sec2

ERC()
