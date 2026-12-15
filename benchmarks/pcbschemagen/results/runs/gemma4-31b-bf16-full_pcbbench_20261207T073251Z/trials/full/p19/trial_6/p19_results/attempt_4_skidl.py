from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd_pri = Net("GND_PRI")
vdd_logic = Net("VDD_LOGIC") 

# Isolation domains
gnd_hb1 = Net("GND_HB1")
vdd_hb1 = Net("VDD_HB1")
vee_hb1 = Net("VEE_HB1")

gnd_hb2 = Net("GND_HB2")
vdd_hb2 = Net("VDD_HB2")
vee_hb2 = Net("VEE_HB2")

# Control signals
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Power path nodes
sw1 = Net("SW1")
sw2 = Net("SW2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")

# --- Primary Logic Supply ---
u_reg = Part("test", "TPS54302", footprint="test:TPS54302")
u_reg[3] += vdd_logic
u_reg[1] += gnd_pri
u_reg[5] += Net("NC_REG_EN")

# Decoupling for TPS54302 VIN
c_reg_vin = C_0805(value="100nF")
c_reg_vin[1] += vdd_logic
c_reg_vin[2] += gnd_pri

# Buck output filter to create VCC_PRI
# Note: To avoid role conflict, we use a small inductor (L_0805) to separate SW and VDD
l_reg_out = Part("test", "L", value="1uH", footprint="test:L_0805")
u_reg[2] += l_reg_out[1]
vcc_pri = Net("VCC_PRI")
l_reg_out[2] += vcc_pri

c_reg_out = C_0805(value="10uF")
c_reg_out[1] += vcc_pri
c_reg_out[2] += gnd_pri

# Feedback divider
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="4.7k")
vcc_pri += r_fb1[1]
r_fb1[2] += u_reg[4]
u_reg[4] += r_fb2[1]
r_fb2[2] += gnd_pri

c_boot = C_0805(value="100nF")
c_boot[1] += u_reg[6]
c_boot[2] += u_reg[2] # Boot cap across BOOT and SW

# --- Isolated DC/DCs ---
iso1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso1[1] += vdd_logic
iso1[2] += gnd_pri
iso1[7] += vdd_hb1
iso1[6] += gnd_hb1
iso1[5] += vee_hb1

# Decoupling for ISO1 Primary
c_iso1_vin = C_0805(value="100nF")
c_iso1_vin[1] += vdd_logic
c_iso1_vin[2] += gnd_pri

iso2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso2[1] += vdd_logic
iso2[2] += gnd_pri
iso2[7] += vdd_hb2
iso2[6] += gnd_hb2
iso2[5] += vee_hb2

# Decoupling for ISO2 Primary
c_iso2_vin = C_0805(value="100nF")
c_iso2_vin[1] += vdd_logic
c_iso2_vin[2] += gnd_pri

# --- Half-Bridge 1 ---
u_drv1 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv1[15] += vcc_pri
u_drv1[9] += gnd_pri
u_drv1[3] += gnd_pri
u_drv1[14] += vcc_pri 
u_drv1[10] += pwm_1h
u_drv1[11] += pwm_1l
u_drv1[5] += vdd_hb1
u_drv1[8] += vee_hb1
u_drv1[1] += Net("NC_U1_1")
u_drv1[2] += Net("NC_U1_2")
u_drv1[7] += Net("NC_U1_7")
u_drv1[12] += Net("NC_U1_12")
u_drv1[13] += Net("NC_U1_13")
u_drv1[16] += Net("NC_U1_16")

c_dec1 = C_0805(value="100nF")
c_dec1[1] += vdd_hb1
c_dec1[2] += gnd_hb1

q1 = MOSFET() 
q2 = MOSFET() 
q1[2] += vin
q1[3] += sw1
q2[2] += sw1
q2[3] += gnd_hb1

# Output cap for HB1 stability
c_sw1 = C_film(value="1uF")
c_sw1[1] += sw1
c_sw1[2] += gnd_hb1

# Gate Drive HB1
r1_on, r1_off, d1_off = R_0805(value="10"), R_0805(value="10"), D_SOD123()
u_drv1[4] += r1_on[1]
r1_on[2] += q1[1]
u_drv1[4] += d1_off[1]
d1_off[2] += r1_off[1]
r1_off[2] += q1[1]

r2_on, r2_off, d2_off = R_0805(value="10"), R_0805(value="10"), D_SOD123()
u_drv1[6] += r2_on[1]
r2_on[2] += q2[1]
u_drv1[6] += d2_off[1]
d2_off[2] += r2_off[1]
r2_off[2] += q2[1]

# --- Half-Bridge 2 ---
u_drv2 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv2[15] += vcc_pri
u_drv2[9] += gnd_pri
u_drv2[3] += gnd_pri
u_drv2[14] += vcc_pri
u_drv2[10] += pwm_2h
u_drv2[11] += pwm_2l
u_drv2[5] += vdd_hb2
u_drv2[8] += vee_hb2
u_drv2[1] += Net("NC_U2_1")
u_drv2[2] += Net("NC_U2_2")
u_drv2[7] += Net("NC_U2_7")
u_drv2[12] += Net("NC_U2_12")
u_drv2[13] += Net("NC_U2_13")
u_drv2[16] += Net("NC_U2_16")

c_dec2 = C_0805(value="100nF")
c_dec2[1] += vdd_hb2
c_dec2[2] += gnd_hb2

q3 = MOSFET() 
q4 = MOSFET() 
q3[2] += vout
q3[3] += sw2
q4[2] += sw2
q4[3] += gnd_hb2

# Output cap for HB2 stability
c_sw2 = C_film(value="1uF")
c_sw2[1] += sw2
c_sw2[2] += gnd_hb2

# Gate Drive HB2
r3_on, r3_off, d3_off = R_0805(value="10"), R_0805(value="10"), D_SOD123()
u_drv2[4] += r3_on[1]
r3_on[2] += q3[1]
u_drv2[4] += d3_off[1]
d3_off[2] += r3_off[1]
r3_off[2] += q3[1]

r4_on, r4_off, d4_off = R_0805(value="10"), R_0805(value="10"), D_SOD123()
u_drv2[6] += r4_on[1]
r4_on[2] += q4[1]
u_drv2[6] += d4_off[1]
d4_off[2] += r4_off[1]
r4_off[2] += q4[1]

# --- Power Inductor ---
l_power = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_power[1,2,3,4,5,6] += sw1
l_power[7,8,9,10,11,12] += sw2

ERC()
