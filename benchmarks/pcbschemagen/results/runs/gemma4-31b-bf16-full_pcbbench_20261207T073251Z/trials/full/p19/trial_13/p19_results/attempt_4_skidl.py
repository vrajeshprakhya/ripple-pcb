from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
gnd_pri = Net("GND_PRI")
vcc_pri = Net("VCC_PRI")

# Isolation Domains
gnd_sec1 = Net("GND_SEC1")
vdd_sec1 = Net("VDD_SEC1")
vee_sec1 = Net("VEE_SEC1")

gnd_sec2 = Net("GND_SEC2")
vdd_sec2 = Net("VDD_SEC2")
vee_sec2 = Net("VEE_SEC2")

# PWM Inputs
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film_temp = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")
DRIVER = Part("test", "UCC21710", TEMPLATE, footprint="test:UCC21710")
ISO_DC = Part("test", "MGJ2D121505SC", TEMPLATE, footprint="test:MGJ2D121505SC")

# --- Power Supply ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += Net("AUX_VIN") 
u_buck[1] += gnd_pri
u_buck[2] += vcc_pri
u_buck[4] += vcc_pri 
u_buck[5] += NC
u_buck[6] += NC

# Decoupling for Buck
c_buck_dec = C_0805(value="100nF")
c_buck_dec[1] += vcc_pri
c_buck_dec[2] += gnd_pri

# Isolated DC-DCs for drivers
iso1 = ISO_DC()
iso1[1] += vcc_pri
iso1[2] += gnd_pri
iso1[7] += vdd_sec1
iso1[6] += gnd_sec1
iso1[5] += vee_sec1

iso2 = ISO_DC()
iso2[1] += vcc_pri
iso2[2] += gnd_pri
iso2[7] += vdd_sec2
iso2[6] += gnd_sec2
iso2[5] += vee_sec2

# --- Half-Bridge 1 (Input Side) ---
drv1 = DRIVER()
drv1[15] += vcc_pri
drv1[9] += gnd_pri
drv1[3] += gnd_pri
drv1[14] += vcc_pri 
drv1[10] += pwm_1h
drv1[11] += pwm_1l
drv1[5] += vdd_sec1
drv1[8] += vee_sec1

# Decoupling for Driver 1
c_drv1_dec = C_0805(value="100nF")
c_drv1_dec[1] += vdd_sec1
c_drv1_dec[2] += gnd_sec1

q1h = MOSFET()
q1l = MOSFET()

# Gate Drive Q1H (Split R for on/off speed)
r1h_on = R_0805(value="10")
d1h_on = D_SOD123()
r1h_off = R_0805(value="47")
d1h_off = D_SOD123()
drv1[4] += r1h_on[1]
r1h_on[2] += d1h_on[1]
d1h_on[2] += q1h[1]
drv1[4] += d1h_off[1]
d1h_off[2] += r1h_off[1]
r1h_off[2] += q1h[1]

# Gate Drive Q1L
r1l_on = R_0805(value="10")
d1l_on = D_SOD123()
r1l_off = R_0805(value="47")
d1l_off = D_SOD123()
drv1[6] += r1l_on[1]
r1l_on[2] += d1l_on[1]
d1l_on[2] += q1l[1]
drv1[6] += d1l_off[1]
d1l_off[2] += r1l_off[1]
r1l_off[2] += q1l[1]

q1h[2] += vin
q1h[3] += Net("SW1")
q1l[2] += Net("SW1")
q1l[3] += gnd_sec1

# --- Half-Bridge 2 (Output Side) ---
drv2 = DRIVER()
drv2[15] += vcc_pri
drv2[9] += gnd_pri
drv2[3] += gnd_pri
drv2[14] += vcc_pri
drv2[10] += pwm_2h
drv2[11] += pwm_2l
drv2[5] += vdd_sec2
drv2[8] += vee_sec2

# Decoupling for Driver 2
c_drv2_dec = C_0805(value="100nF")
c_drv2_dec[1] += vdd_sec2
c_drv2_dec[2] += gnd_sec2

q2h = MOSFET()
q2l = MOSFET()

# Gate Drive Q2H
r2h_on = R_0805(value="10")
d2h_on = D_SOD123()
r2h_off = R_0805(value="47")
d2h_off = D_SOD123()
drv2[4] += r2h_on[1]
r2h_on[2] += d2h_on[1]
d2h_on[2] += q2h[1]
drv2[4] += d2h_off[1]
d2h_off[2] += r2h_off[1]
r2h_off[2] += q2h[1]

# Gate Drive Q2L
r2l_on = R_0805(value="10")
d2l_on = D_SOD123()
r2l_off = R_0805(value="47")
d2l_off = D_SOD123()
drv2[6] += r2l_on[1]
r2l_on[2] += d2l_on[1]
d2l_on[2] += q2l[1]
drv2[6] += d2l_off[1]
d2l_off[2] += r2l_off[1]
r2l_off[2] += q2l[1]

q2h[2] += vout
q2h[3] += Net("SW2")
q2l[2] += Net("SW2")
q2l[3] += gnd_sec2

# --- Power Path ---
l_main = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_main[1,2,3,4,5,6] += Net("SW1")
l_main[7,8,9,10,11,12] += Net("SW2")

# Bulk Capacitors
c_vin = C_film_temp(value="1uF")
c_vin[1] += vin
c_vin[2] += gnd_pri

c_vout = C_film_temp(value="1uF")
c_vout[1] += vout
c_vout[2] += gnd_sec2

# Unused pins
drv1[1, 2, 7, 12, 13, 16] += NC
drv2[1, 2, 7, 12, 13, 16] += NC

ERC()
