from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_12v = Net("VDD_12V")

# Control signals
pwm_1_h = Net("PWM_1_H")
pwm_1_l = Net("PWM_1_L")
pwm_2_h = Net("PWM_2_H")
pwm_2_l = Net("PWM_2_L")

# Output nodes
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Isolation domains
gnd_sec_1 = Net("GND_SEC_1")
gnd_sec_2 = Net("GND_SEC_2")
vdd_sec_1 = Net("VDD_SEC_1")
vee_sec_1 = Net("VEE_SEC_1")
vdd_sec_2 = Net("VDD_SEC_2")
vee_sec_2 = Net("VEE_SEC_2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Primary Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri

# Fix: Decoupling on buck_vin
c_buck_vin = C_0805(value="100nF")
c_buck_vin[1] += vin
c_buck_vin[2] += gnd_pri

# Fix: BOOT pin must have a capacitor to SW, not a direct connection
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[2] # SW
c_boot[2] += u_buck[6] # BOOT

# Fix: Use unique nets for NC pins to avoid role conflicts
u_buck[5] += Net("NC_BUCK_EN")

# Buck output filter
l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
l_buck[1] += u_buck[2]
l_buck[2] += vdd_12v
c_buck_out = C_0805(value="10uF")
c_buck_out[1] += vdd_12v
c_buck_out[2] += gnd_pri

# Feedback divider for 12V
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="4.7k")
vdd_12v += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

# --- Isolated Power Supplies ---
iso1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso1[1] += vdd_12v
iso1[2] += gnd_pri
iso1[7] += vdd_sec_1
iso1[6] += gnd_sec_1
iso1[5] += vee_sec_1

iso2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso2[1] += vdd_12v
iso2[2] += gnd_pri
iso2[7] += vdd_sec_2
iso2[6] += gnd_sec_2
iso2[5] += vee_sec_2

# --- Half-Bridge 1 ---
u_drv1 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv1[15] += vdd_12v
u_drv1[9] += gnd_pri
u_drv1[14] += vdd_12v
u_drv1[10] += pwm_1_h
u_drv1[11] += pwm_1_l
u_drv1[5] += vdd_sec_1
u_drv1[8] += vee_sec_1
u_drv1[3] += gnd_sec_1

c_drv1_vcc = C_0805(value="100nF")
c_drv1_vcc[1] += vdd_12v
c_drv1_vcc[2] += gnd_pri
c_drv1_vdd = C_0805(value="100nF")
c_drv1_vdd[1] += vdd_sec_1
c_drv1_vdd[2] += gnd_sec_1

q1h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q1l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q1h[2] += vin
q1h[3] += vsw_1
q1l[2] += vsw_1
q1l[3] += gnd_sec_1

# Gate Drive HB1 High Side
r1h_on = R_0805(value="10")
r1h_off = R_0805(value="4.7k")
d1h_on = D_SOD123()
d1h_off = D_SOD123()
u_drv1[4] += r1h_on[1]
u_drv1[4] += d1h_off[1]
r1h_on[2] += q1h[1]
d1h_off[2] += q1h[1]
u_drv1[4] += r1h_off[1]
d1h_on[1] += q1h[1]
r1h_off[2] += d1h_on[2]

# Gate Drive HB1 Low Side
r1l_on = R_0805(value="10")
r1l_off = R_0805(value="4.7k")
d1l_on = D_SOD123()
d1l_off = D_SOD123()
u_drv1[6] += r1l_on[1]
u_drv1[6] += d1l_off[1]
r1l_on[2] += q1l[1]
d1l_off[2] += q1l[1]
u_drv1[6] += r1l_off[1]
d1l_on[1] += q1l[1]
r1l_off[2] += d1l_on[2]

# --- Half-Bridge 2 ---
u_drv2 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv2[15] += vdd_12v
u_drv2[9] += gnd_pri
u_drv2[14] += vdd_12v
u_drv2[10] += pwm_2_h
u_drv2[11] += pwm_2_l
u_drv2[5] += vdd_sec_2
u_drv2[8] += vee_sec_2
u_drv2[3] += gnd_sec_2

c_drv2_vcc = C_0805(value="100nF")
c_drv2_vcc[1] += vdd_12v
c_drv2_vcc[2] += gnd_pri
c_drv2_vdd = C_0805(value="100nF")
c_drv2_vdd[1] += vdd_sec_2
c_drv2_vdd[2] += gnd_sec_2

q2h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2h[2] += vin
q2h[3] += vsw_2
q2l[2] += vsw_2
q2l[3] += gnd_sec_2

# Gate Drive HB2 High Side
r2h_on = R_0805(value="10")
r2h_off = R_0805(value="4.7k")
d2h_on = D_SOD123()
d2h_off = D_SOD123()
u_drv2[4] += r2h_on[1]
u_drv2[4] += d2h_off[1]
r2h_on[2] += q2h[1]
d2h_off[2] += q2h[1]
u_drv2[4] += r2h_off[1]
d2h_on[1] += q2h[1]
r2h_off[2] += d2h_on[2]

# Gate Drive HB2 Low Side
r2l_on = R_0805(value="10")
r2l_off = R_0805(value="4.7k")
d2l_on = D_SOD123()
d2l_off = D_SOD123()
u_drv2[6] += r2l_on[1]
u_drv2[6] += d2l_off[1]
r2l_on[2] += q2l[1]
d2l_off[2] += q2l[1]
u_drv2[6] += r2l_off[1]
d2l_on[1] += q2l[1]
r2l_off[2] += d2l_on[2]

# --- Unused Pins (Unique nets to avoid role conflict) ---
u_drv1[1] += Net("NC_D1_1")
u_drv1[2] += Net("NC_D1_2")
u_drv1[7] += Net("NC_D1_7")
u_drv1[12] += Net("NC_D1_12")
u_drv1[13] += Net("NC_D1_13")
u_drv1[16] += Net("NC_D1_16")

u_drv2[1] += Net("NC_D2_1")
u_drv2[2] += Net("NC_D2_2")
u_drv2[7] += Net("NC_D2_7")
u_drv2[12] += Net("NC_D2_12")
u_drv2[13] += Net("NC_D2_13")
u_drv2[16] += Net("NC_D2_16")

# DC Link Capacitors
c_link1 = Part("test", "C_film", footprint="test:C_film")
c_link1[1] += vin
c_link1[2] += gnd_pri

ERC()
