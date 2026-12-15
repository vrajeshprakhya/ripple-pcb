from skidl import *

# Nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Power rails
vcc_logic = Net("VCC_LOGIC")
vdd_hs = Net("VDD_HS")
vee_hs = Net("VEE_HS")
gnd_hs = Net("GND_HS")
vdd_ls = Net("VDD_LS")
gnd_ls = Net("GND_LS")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Power Stage ---
q_hs = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_ls = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# Q_HS: Drains to VIN, Sources to VSW_1
for p in range(9, 17): q_hs[p] += vin
for p in range(1, 7): q_hs[p] += vsw_1

# Q_LS: Drains to VSW_1, Sources to GND_PRI
for p in range(9, 17): q_ls[p] += vsw_1
for p in range(1, 7): q_ls[p] += gnd_pri

# --- LLC Resonant Tank ---
c_res = Part("test", "C_film", footprint="test:C_film")
l_res = Part("test", "Inductor_power", footprint="test:Inductor_power")
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")

vsw_1 += c_res[1]
c_res[2] += l_res[1]
for p in range(1, 7): l_res[p] += c_res[2] # Terminal A
for p in range(7, 13): l_res[p] += xfmr[1] # Terminal B to Pri_1

for p in range(1, 4): xfmr[p] += l_res[7] # Pri_1 pins together
for p in range(4, 7): xfmr[p] += vsw_1    # Pri_2 to midpoint
for p in range(7, 10): xfmr[p] += vsw_2   # Sec_1 to output
for p in range(10, 13): xfmr[p] += NC     # Sec_2 not used

# --- Isolated Gate Driver ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_logic
u_drv[9] += gnd_pri
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[14] += vcc_logic
u_drv[3] += gnd_pri
u_drv[1] += NC
u_drv[2] += NC
u_drv[7] += NC
u_drv[12] += NC
u_drv[13] += NC
u_drv[16] += NC

# Isolated Power for High Side
iso_dc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_dc[1] += vin
iso_dc[2] += gnd_pri
iso_dc[7] += vdd_hs
iso_dc[6] += gnd_hs
iso_dc[5] += vee_hs

u_drv[5] += vdd_hs
u_drv[8] += vee_hs

# --- Gate Resistor Structures ---
# High Side Gate
r_on_hs = R_0805(value="10")
d_off_hs = D_SOD123()
u_drv[4] += r_on_hs[1]
r_on_hs[2] += q_hs[8]
d_off_hs[1] += q_hs[8]
d_off_hs[2] += u_drv[4]
q_hs[7] += gnd_hs # Kelvin Source

# Low Side Gate
r_on_ls = R_0805(value="10")
d_off_ls = D_SOD123()
u_drv[6] += r_on_ls[1]
r_on_ls[2] += q_ls[8]
d_off_ls[1] += q_ls[8]
d_off_ls[2] += u_drv[6]
q_ls[7] += gnd_ls
gnd_ls += gnd_pri

# --- Decoupling ---
c_dec_vcc = C_0805(value="100nF")
c_dec_vcc[1] += vcc_logic
c_dec_vcc[2] += gnd_pri

c_dec_vdd_hs = C_0805(value="100nF")
c_dec_vdd_hs[1] += vdd_hs
c_dec_vdd_hs[2] += gnd_hs

# Assuming VDD_LS is provided or derived
c_dec_vdd_ls = C_0805(value="100nF")
c_dec_vdd_ls[1] += vdd_ls
c_dec_vdd_ls[2] += gnd_ls

ERC()
