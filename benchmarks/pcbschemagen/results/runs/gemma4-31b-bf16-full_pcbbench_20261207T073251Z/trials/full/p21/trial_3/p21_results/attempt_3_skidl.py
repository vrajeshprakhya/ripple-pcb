from skidl import *

# Nets
vin = Net("VIN")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
gnd_pri = Net("GND_PRI")
vcc_12v = Net("VCC_12V")

# Isolation domains
gnd_hs = Net("GND_HS")
vdd_hs = Net("VDD_HS")
vee_hs = Net("VEE_HS")

# Output ports
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# 1. Primary Power Supply (Buck)
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC
u_buck[2] += vcc_12v 
u_buck[4] += vcc_12v 
u_buck[6] += vcc_12v 

c_buck_in = C_0805(value="10uF")
c_buck_in[1] += vin
c_buck_in[2] += gnd_pri
c_buck_out = C_0805(value="100nF")
c_buck_out[1] += vcc_12v
c_buck_out[2] += gnd_pri

# 2. Isolated Gate Driver Power (High Side)
iso_dc_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_dc_hs[1] += vcc_12v
iso_dc_hs[2] += gnd_pri
iso_dc_hs[7] += vdd_hs
iso_dc_hs[6] += gnd_hs
iso_dc_hs[5] += vee_hs

# 3. Gate Driver IC
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_12v
u_drv[9] += gnd_pri
u_drv[14] += vcc_12v 
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[1] += NC
u_drv[2] += NC
u_drv[12] += NC
u_drv[13] += NC
u_drv[16] += NC
u_drv[7] += NC

# High Side Driver Power
u_drv[5] += vdd_hs
u_drv[3] += gnd_hs
u_drv[8] += vee_hs

# 4. MOSFETs and Gate Networks
q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# HS Connections
q_hs[2] += vin
q_hs[3] += vsw_1 # Source is the switch node

# LS Connections
q_ls[2] += vsw_1 # Drain is the switch node
q_ls[3] += gnd_pri

# Gate Network HS
r_on_hs = R_0805(value="10")
r_off_hs = R_0805(value="4.7k")
d_off_hs = D_SOD123()

u_drv[4] += r_on_hs[1]
u_drv[4] += d_off_hs[1]
d_off_hs[2] += r_off_hs[1]
r_on_hs[2] += q_hs[1]
r_off_hs[2] += q_hs[1]

# Gate Network LS
r_on_ls = R_0805(value="10")
r_off_ls = R_0805(value="4.7k")
d_off_ls = D_SOD123()

u_drv[6] += r_on_ls[1]
u_drv[6] += d_off_ls[1]
d_off_ls[2] += r_off_ls[1]
r_on_ls[2] += q_ls[1]
r_off_ls[2] += q_ls[1]

# 5. LLC Resonant Tank
c_res = Part("test", "C_film", footprint="test:C_film")
l_res = Part("test", "Inductor_power", footprint="test:Inductor_power")
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")

# Switch Node -> C_res
vsw_1 += c_res[1]

# C_res -> L_res (Pins 1-6 are Terminal A)
c_res[2] += l_res[1]
l_res[1,2,3,4,5,6] += Net("L_RES_A")

# L_res -> Transformer Pri_1 (Pins 7-12 are Terminal B)
l_res[7,8,9,10,11,12] += Net("L_RES_B")
xfmr[1,2,3] += Net("L_RES_B")

# Transformer Pri_2 to GND_PRI
xfmr[4,5,6] += gnd_pri

# Output Port
xfmr[7,8,9] += vsw_2

# Decoupling for Driver VDD
c_vdd_hs = C_0805(value="100nF")
c_vdd_hs[1] += vdd_hs
c_vdd_hs[2] += gnd_hs

ERC()
