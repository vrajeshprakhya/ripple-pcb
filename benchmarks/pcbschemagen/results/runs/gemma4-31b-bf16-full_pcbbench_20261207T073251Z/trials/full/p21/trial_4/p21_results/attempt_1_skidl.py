from skidl import *

# Nets
vin = Net("VIN")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
gnd_pri = Net("GND_PRI")
vcc_pri = Net("VCC_PRI")

# Output Nets
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Isolation Domains
gnd_hs = Net("GND_HS")
vdd_hs = Net("VDD_HS")
vee_hs = Net("VEE_HS")

gnd_ls = Net("GND_LS")
vdd_ls = Net("VDD_LS")
vee_ls = Net("VEE_LS")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# 1. Primary Power Supply (Buck)
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC # EN floating = enabled
# Simple buck output setup
l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
c_buck = C_0805(value="100uF")
u_buck[2] += l_buck[1]
l_buck[2] += vcc_pri
c_buck[1] += vcc_pri
c_buck[2] += gnd_pri
u_buck[4] += vcc_pri # Simplified FB for example
u_buck[6] += NC # Boot handled internally or via cap

# 2. Isolated DC/DC for Gate Drivers
# High Side Supply
iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vcc_pri
iso_hs[2] += gnd_pri
iso_hs[7] += vdd_hs
iso_hs[6] += gnd_hs
iso_hs[5] += vee_hs

# Low Side Supply
iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_ls[1] += vcc_pri
iso_ls[2] += gnd_pri
iso_ls[7] += vdd_ls
iso_ls[6] += gnd_ls
iso_ls[5] += vee_ls

# 3. Gate Driver
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_pri
u_drv[9] += gnd_pri
u_drv[14] += vcc_pri # Enable
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[3] += gnd_pri
u_drv[12] += NC
u_drv[13] += NC
u_drv[1] += NC
u_drv[2] += NC
u_drv[7] += NC
u_drv[16] += NC

# Driver Power Rails
u_drv[5] += vdd_hs # Using high side rail for VDD
u_drv[8] += vee_hs # Using high side rail for VEE
# Note: In a real dual-channel, VDD/VEE are often shared or split. 
# For this task, we map the outputs to the respective MOSFETs.

# 4. MOSFETs (Half-Bridge)
q_hs = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_ls = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# High Side Connections
q_hs[9,10,11,12,13,14,15,16] += vin
q_hs[1,2,3,4,5,6] += Net("SW_NODE")
q_hs[7] += gnd_hs

# Low Side Connections
q_ls[9,10,11,12,13,14,15,16] += Net("SW_NODE")
q_ls[1,2,3,4,5,6] += gnd_pri
q_ls[7] += gnd_ls

# 5. Gate Resistor Networks (Turn-on/off control)
# High Side
r_on_h = R_0805(value="10")
d_off_h = D_SOD123()
r_off_h = R_0805(value="4.7")
u_drv[4] += r_on_h[1]
u_drv[4] += d_off_h[1]
r_on_h[2] += q_hs[8]
d_off_h[2] += r_off_h[1]
r_off_h[2] += q_hs[8]

# Low Side
r_on_l = R_0805(value="10")
d_off_l = D_SOD123()
r_off_l = R_0805(value="4.7")
u_drv[6] += r_on_l[1]
u_drv[6] += d_off_l[1]
r_on_l[2] += q_ls[8]
d_off_l[2] += r_off_l[1]
r_off_l[2] += q_ls[8]

# 6. LLC Resonant Tank
c_res = Part("test", "C_film", footprint="test:C_film")
l_res = Part("test", "Inductor_power", footprint="test:Inductor_power")
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")

# Path: SW_NODE -> C_res -> L_res -> Xfmr_Pri1
Net("SW_NODE") += c_res[1]
c_res[2] += l_res[1,2,3,4,5,6]
l_res[7,8,9,10,11,12] += xfmr[1,2,3]

# Transformer primary terminals
xfmr[1,2,3] += vsw_1
xfmr[4,5,6] += vsw_2
xfmr[4,5,6] += gnd_pri # Midpoint/Return

# Decoupling
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vcc_pri
c_dec1[2] += gnd_pri

c_dec2 = C_0805(value="100nF")
c_dec2[1] += vdd_hs
c_dec2[2] += gnd_hs

c_dec3 = C_0805(value="100nF")
c_dec3[1] += vdd_ls
c_dec3[2] += gnd_ls

ERC()
