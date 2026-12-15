from skidl import *

# Nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
vcc_12v = Net("VCC_12V")
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# 1. Half-Bridge MOSFETs
q_hs = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_ls = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# High-side: Drains to VIN, Sources to VSW_1, KS to GND_HS
for p in range(9, 17): vin += q_hs[p]
for p in range(1, 7): vsw_1 += q_hs[p]
gnd_hs = Net("GND_HS")
gnd_hs += q_hs[7]

# Low-side: Drains to VSW_1, Sources to GND_PRI, KS to GND_PRI
for p in range(9, 17): vsw_1 += q_ls[p]
for p in range(1, 7): gnd_pri += q_ls[p]
gnd_pri += q_ls[7]

# 2. Resonant Network
c_res = Part("test", "C_film", footprint="test:C_film")
l_res = Part("test", "Inductor_power", footprint="test:Inductor_power")
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")

vsw_1 += c_res[1]
c_res[2] += l_res[1]
for p in range(2, 7): l_res[p] += l_res[1] # Tie all A pins together
for p in range(7, 13): l_res[p] += xfmr[1] # Tie all B pins to transformer Pri_1
for p in range(2, 4): xfmr[p] += xfmr[1] # Tie Pri_1 pins together
for p in range(4, 7): gnd_pri += xfmr[p] # Tie Pri_2 pins to GND_PRI

# 3. Isolated Gate Driver
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_12v
u_drv[9] += gnd_pri
u_drv[3] += gnd_pri
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[14] += vcc_12v
u_drv[1] += NC
u_drv[2] += NC
u_drv[7] += NC
u_drv[12] += NC
u_drv[13] += NC
u_drv[16] += NC

# 4. Isolated Power for High Side
iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pwr[1] += vcc_12v
iso_pwr[2] += gnd_pri
vdd_hs = Net("VDD_HS")
vee_hs = Net("VEE_HS")
iso_pwr[7] += vdd_hs
iso_pwr[6] += gnd_hs
iso_pwr[5] += vee_hs

# Driver Power Connections
u_drv[5] += vdd_hs
u_drv[8] += vee_hs

# Decoupling
c_dec_hs = C_0805(value="100nF")
c_dec_hs[1] += vdd_hs
c_dec_hs[2] += gnd_hs

c_dec_pri = C_0805(value="100nF")
c_dec_pri[1] += vcc_12v
c_dec_pri[2] += gnd_pri

# 5. Gate Drive Circuitry (Separate On/Off)
# High Side
r_on_hs = R_0805(value="10")
r_off_hs = R_0805(value="4.7")
d_off_hs = D_SOD123()

u_drv[4] += r_on_hs[1]
u_drv[4] += d_off_hs[1]
d_off_hs[2] += r_off_hs[1]
r_on_hs[2] += q_hs[8]
r_off_hs[2] += q_hs[8]

# Low Side
r_on_ls = R_0805(value="10")
r_off_ls = R_0805(value="4.7")
d_off_ls = D_SOD123()

u_drv[6] += r_on_ls[1]
u_drv[6] += d_off_ls[1]
d_off_ls[2] += r_off_ls[1]
r_on_ls[2] += q_ls[8]
r_off_ls[2] += q_ls[8]

# Output mapping
vsw_2 += gnd_pri

ERC()
