from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
gnd_pri = Net("GND_PRI")
vcc_pri = Net("VCC_PRI") # 12V rail for logic/DC-DC primary

# Isolation Domains
gnd_sec1 = Net("GND_SEC1")
vdd_sec1 = Net("VDD_SEC1")
vee_sec1 = Net("VEE_SEC1")

gnd_sec2 = Net("GND_SEC2")
vdd_sec2 = Net("VDD_SEC2")
vee_sec2 = Net("VEE_SEC2")

# Power Rails
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
MOSFET = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
DRIVER = Part("test", "UCC21710", footprint="test:UCC21710")
ISO_DC = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")

# --- Power Supply for Drivers ---
# Buck regulator to provide VCC_PRI from a lower voltage source (assuming 12V input for TPS54302)
# In a real 200V system, a separate auxiliary supply is used.
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += Net("AUX_VIN") # 12V-24V source
u_buck[1] += gnd_pri
u_buck[2] += vcc_pri
u_buck[4] += vcc_pri # Simplified FB for demo
u_buck[5] += NC
u_buck[6] += NC
C_0805(value="100nF")[1] += vcc_pri
C_0805(value="100nF")[2] += gnd_pri

# Isolated DC-DCs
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
drv1[14] += vcc_pri # Enable
drv1[10] += pwm_1h
drv1[11] += pwm_1l
drv1[5] += vdd_sec1
drv1[8] += vee_sec1
C_0805(value="100nF")[1] += vdd_sec1
C_0805(value="100nF")[2] += gnd_sec1

# MOSFETs HB1
q1h = MOSFET() # High Side
q1l = MOSFET() # Low Side

# Gate Drive Circuitry for Q1H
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

# Gate Drive Circuitry for Q1L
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

# HB1 Connections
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
C_0805(value="100nF")[1] += vdd_sec2
C_0805(value="100nF")[2] += gnd_sec2

# MOSFETs HB2
q2h = MOSFET()
q2l = MOSFET()

# Gate Drive Circuitry for Q2H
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

# Gate Drive Circuitry for Q2L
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

# HB2 Connections
q2h[2] += vout
q2h[3] += Net("SW2")
q2l[2] += Net("SW2")
q2l[3] += gnd_sec2

# --- Power Path ---
l_main = Part("test", "Inductor_power", footprint="test:Inductor_power")
# Connect all A pins to SW1
l_main[1,2,3,4,5,6] += Net("SW1")
# Connect all B pins to SW2
l_main[7,8,9,10,11,12] += Net("SW2")

# Bulk Capacitors
C_film(value="1uF")[1] += vin
C_film(value="1uF")[2] += gnd_pri
C_film(value="1uF")[1] += vout
C_film(value="1uF")[2] += gnd_sec2

# Unused pins
drv1[1, 2, 7, 12, 13, 16] += NC
drv2[1, 2, 7, 12, 13, 16] += NC

ERC()
