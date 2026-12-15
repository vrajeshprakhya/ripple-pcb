from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd_pri = Net("GND_PRI")
vdd_logic = Net("VDD_LOGIC") # 12V for DC/DC primaries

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
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")

# --- Power Supply for Drivers ---
# Primary Logic Supply (Assuming vdd_logic is available from a pre-regulator)
# We use the TPS54302 to provide a clean VCC for the driver logic side
u_reg = Part("test", "TPS54302", footprint="test:TPS54302")
u_reg[3] += vdd_logic
u_reg[1] += gnd_pri
u_reg[5] += NC # EN floating
u_reg[6] += C_0805(value="100nF")[1]
C_0805(value="100nF")[2] += gnd_pri # Boot cap
vcc_pri = Net("VCC_PRI")
u_reg[2] += vcc_pri # SW as output for simple reg
c_out = C_0805(value="10uF")
c_out[1] += vcc_pri
c_out[2] += gnd_pri

# Isolated DC/DCs
iso1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso1[1] += vdd_logic
iso1[2] += gnd_pri
iso1[7] += vdd_hb1
iso1[6] += gnd_hb1
iso1[5] += vee_hb1

iso2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso2[1] += vdd_logic
iso2[2] += gnd_pri
iso2[7] += vdd_hb2
iso2[6] += gnd_hb2
iso2[5] += vee_hb2

# --- Half-Bridge 1 ---
u_drv1 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv1[15] += vcc_pri
u_drv1[9] += gnd_pri
u_drv1[3] += gnd_pri
u_drv1[14] += vcc_pri # Enable
u_drv1[10] += pwm_1h
u_drv1[11] += pwm_1l
u_drv1[5] += vdd_hb1
u_drv1[8] += vee_hb1
u_drv1[1] += NC
u_drv1[2] += NC
u_drv1[7] += NC
u_drv1[12] += NC
u_drv1[13] += NC
u_drv1[16] += NC

# Decoupling for Driver 1
C_0805(value="100nF")[1] += vdd_hb1
C_0805(value="100nF")[2] += gnd_hb1

# MOSFETs HB1
q1 = MOSFET() # High side
q2 = MOSFET() # Low side
q1[2] += vin
q1[3] += sw1
q2[2] += sw1
q2[3] += gnd_hb1

# Gate Drive HB1 - High Side (Separate On/Off)
r1_on = R_0805(value="10")
r1_off = R_0805(value="10")
d1_off = D_SOD123()
u_drv1[4] += r1_on[1]
r1_on[2] += q1[1]
u_drv1[4] += d1_off[1]
d1_off[2] += r1_off[1]
r1_off[2] += q1[1]

# Gate Drive HB1 - Low Side (Separate On/Off)
r2_on = R_0805(value="10")
r2_off = R_0805(value="10")
d2_off = D_SOD123()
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
u_drv2[1] += NC
u_drv2[2] += NC
u_drv2[7] += NC
u_drv2[12] += NC
u_drv2[13] += NC
u_drv2[16] += NC

# Decoupling for Driver 2
C_0805(value="100nF")[1] += vdd_hb2
C_0805(value="100nF")[2] += gnd_hb2

# MOSFETs HB2
q3 = MOSFET() # High side
q4 = MOSFET() # Low side
q3[2] += vout
q3[3] += sw2
q4[2] += sw2
q4[3] += gnd_hb2

# Gate Drive HB2 - High Side
r3_on = R_0805(value="10")
r3_off = R_0805(value="10")
d3_off = D_SOD123()
u_drv2[4] += r3_on[1]
r3_on[2] += q3[1]
u_drv2[4] += d3_off[1]
d3_off[2] += r3_off[1]
r3_off[2] += q3[1]

# Gate Drive HB2 - Low Side
r4_on = R_0805(value="10")
r4_off = R_0805(value="10")
d4_off = D_SOD123()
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
