from skidl import *

# Nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Power Rails
vcc_logic = Net("VCC_LOGIC")
vdd_hs = Net("VDD_HS")
vee_hs = Net("VEE_HS")
gnd_hs = Net("GND_HS")
vdd_ls = Net("VDD_LS")
vee_ls = Net("VEE_LS")
gnd_ls = Net("GND_LS")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# 1. Primary Power Supply (Buck for Logic)
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
# EN pin: connect to VIN via resistor to ensure EN > 1.3V
r_en = R_0805(value="10k")
vin += r_en[1]
r_en[2] += u_buck[5]
# BOOT pin: requires a bootstrap capacitor to SW
c_boot = C_0805(value="100nF")
u_buck[6] += c_boot[1]
c_boot[2] += u_buck[2]
u_buck[2] += Net("BUCK_SW")
# Feedback divider for ~5V
rfb1 = R_0805(value="10k")
rfb2 = R_0805(value="2.2k")
u_buck[4] += rfb1[2]
rfb1[1] += vcc_logic
rfb2[1] += u_buck[4]
rfb2[2] += gnd_pri
c_buck_out = C_0805(value="10uF")
c_buck_out[1] += vcc_logic
c_buck_out[2] += gnd_pri
# Decoupling for buck_vin
c_buck_vin = C_0805(value="10uF")
c_buck_vin[1] += vin
c_buck_vin[2] += gnd_pri

# 2. Isolated Power for Drivers
u_iso_dc_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso_dc_hs[1] += vcc_logic
u_iso_dc_hs[2] += gnd_pri
u_iso_dc_hs[7] += vdd_hs
u_iso_dc_hs[6] += gnd_hs
u_iso_dc_hs[5] += vee_hs

u_iso_dc_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso_dc_ls[1] += vcc_logic
u_iso_dc_ls[2] += gnd_pri
u_iso_dc_ls[7] += vdd_ls
u_iso_dc_ls[6] += gnd_ls
u_iso_dc_ls[5] += vee_ls

# 3. Gate Driver
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_logic
u_drv[9] += gnd_pri
u_drv[14] += vcc_logic 
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[2] += NC
u_drv[1] += NC
u_drv[16] += NC
u_drv[12] += NC
u_drv[13] += NC
u_drv[7] += NC 

u_drv[5] += vdd_hs
u_drv[8] += vee_hs
u_drv[3] += gnd_hs 

# 4. MOSFETs
q_hs = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_ls = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

sw_node = Net("SW_NODE")
q_hs[9,10,11,12,13,14,15,16] += vin
q_hs[1,2,3,4,5,6] += sw_node
q_hs[7] += gnd_hs 

q_ls[9,10,11,12,13,14,15,16] += sw_node
q_ls[1,2,3,4,5,6] += gnd_pri
q_ls[7] += gnd_ls 

# 5. Gate Resistor Networks
# High Side Gate
r_on_hs = R_0805(value="10")
r_off_hs = R_0805(value="47")
d_on_hs = D_SOD123()
d_off_hs = D_SOD123()
u_drv[4] += r_on_hs[1]
u_drv[4] += r_off_hs[1]
u_drv[4] += d_on_hs[2]
d_off_hs[1] += u_drv[4]
r_on_hs[2] += q_hs[8]
r_off_hs[2] += q_hs[8]
d_on_hs[1] += q_hs[8]
d_off_hs[2] += q_hs[8]

# Low Side Gate
r_on_ls = R_0805(value="10")
r_off_ls = R_0805(value="47")
d_on_ls = D_SOD123()
d_off_ls = D_SOD123()
u_drv[6] += r_on_ls[1]
u_drv[6] += r_off_ls[1]
u_drv[6] += d_on_ls[2]
d_off_ls[1] += u_drv[6]
r_on_ls[2] += q_ls[8]
r_off_ls[2] += q_ls[8]
d_on_ls[1] += q_ls[8]
d_off_ls[2] += q_ls[8]

# 6. LLC Resonant Tank
c_res = Part("test", "C_film", footprint="test:C_film")
l_res = Part("test", "Inductor_power", footprint="test:Inductor_power")
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")

sw_node += c_res[1]
c_res[2] += l_res[1,2,3,4,5,6]
l_res_out = Net("L_RES_OUT")
l_res[7,8,9,10,11,12] += l_res_out
xfmr[1,2,3] += l_res_out

xfmr[4,5,6] += gnd_pri
xfmr[7,8,9] += vsw_1
xfmr[10,11,12] += vsw_2

# Decoupling
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vcc_logic
c_dec1[2] += gnd_pri

c_dec2 = C_0805(value="100nF")
c_dec2[1] += vdd_hs
c_dec2[2] += gnd_hs

c_dec3 = C_0805(value="100nF")
c_dec3[1] += vdd_ls
c_dec3[2] += gnd_ls

ERC()
