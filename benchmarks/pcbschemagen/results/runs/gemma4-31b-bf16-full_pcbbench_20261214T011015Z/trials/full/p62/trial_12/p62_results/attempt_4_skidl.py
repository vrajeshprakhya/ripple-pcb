from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pgnd = Net("PGND")       # Power Ground
gnd = Net("GND")         # Signal Ground
sense_gnd = Net("SENSE_GND") # Dedicated net for sense_minus role
vdd_5v = Net("VDD_5V")
vdd_3v3 = Net("VDD_3V3")

# Isolated Domains
gnd_hs = Net("GND_HS")
gnd_ls = Net("GND_LS")
vdd_hs = Net("VDD_HS")
vdd_ls = Net("VDD_LS")
vee_hs = Net("VEE_HS")
vee_ls = Net("VEE_LS")

# Signals
pwm_hs = Net("PWM_HS")
pwm_ls = Net("PWM_LS")
can_tx = Net("CAN_TX")
can_rx = Net("CAN_RX")
can_h = Net("CANH")
can_l = Net("CANL")
curr_sense_out = Net("CURR_SENSE_OUT")
sw_node = Net("SW_NODE")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_power = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")

# --- Auxiliary Power (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
# Decoupling for buck_vin
c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd

u_buck[5] += Net("NC_BUCK_EN")
# Bootstrap
c_boot = C_0805(value="100nF")
u_buck[6] += c_boot[1]
c_boot[2] += u_buck[2]
# Output filter
l_buck = L_power(value="10uH")
u_buck[2] += l_buck[1,2,3,4,5,6]
l_buck[7,8,9,10,11,12] += vdd_5v
c_out_buck = C_0805(value="10uF")
c_out_buck[1] += vdd_5v
c_out_buck[2] += gnd
# Feedback
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="2.2k")
u_buck[4] += r_fb1[1]
r_fb1[2] += r_fb2[1]
r_fb2[2] += gnd

vdd_3v3 += vdd_5v 

# --- MCU (STM32F103C8T6) ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3
mcu[8] += gnd
mcu[44] += gnd 
mcu[7] += vdd_3v3 
mcu[29] += pwm_hs 
mcu[42] += pwm_ls 
mcu[33] += can_tx 
mcu[32] += can_rx 
mcu[10] += curr_sense_out 
# Mark unused pins as unique NCs
for p in [1, 2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 30, 31, 34, 37, 38, 39, 40, 41, 43, 45, 46]:
    mcu[p] += Net(f"NC_MCU_{p}")

for p in [24, 36, 48]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += mcu[p]
    c_dec[2] += gnd

# --- CAN Transceiver ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd
u_can[1] += can_tx
u_can[4] += can_rx
u_can[7] += can_h
u_can[6] += can_l
u_can[5] += Net("NC_CAN_VREF")
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd_3v3
c_can_dec[2] += gnd

# --- Isolated Gate Drivers ---
# High Side
iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vdd_5v
iso_hs[2] += gnd
iso_hs[7] += vdd_hs
iso_hs[6] += gnd_hs
iso_hs[5] += vee_hs
c_iso_hs_dec = C_0805(value="100nF")
c_iso_hs_dec[1] += vdd_hs
c_iso_hs_dec[2] += gnd_hs

drv_hs = Part("test", "UCC5390E", footprint="test:UCC5390E")
drv_hs[1] += vdd_5v
drv_hs[4] += gnd
drv_hs[2] += pwm_hs
drv_hs[3] += gnd
drv_hs[5] += vdd_hs
drv_hs[7] += gnd_hs
drv_hs[8] += vee_hs
c_drv_hs_dec_pri = C_0805(value="100nF")
c_drv_hs_dec_pri[1] += drv_hs[1]
c_drv_hs_dec_pri[2] += gnd
c_drv_hs_dec_sec = C_0805(value="100nF")
c_drv_hs_dec_sec[1] += vdd_hs
c_drv_hs_dec_sec[2] += gnd_hs

# Low Side
iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_ls[1] += vdd_5v
iso_ls[2] += gnd
iso_ls[7] += vdd_ls
iso_ls[6] += gnd_ls
iso_ls[5] += vee_ls
c_iso_ls_dec = C_0805(value="100nF")
c_iso_ls_dec[1] += vdd_ls
c_iso_ls_dec[2] += gnd_ls

drv_ls = Part("test", "UCC5390E", footprint="test:UCC5390E")
drv_ls[1] += vdd_5v
drv_ls[4] += gnd
drv_ls[2] += pwm_ls
drv_ls[3] += gnd
drv_ls[5] += vdd_ls
drv_ls[7] += gnd_ls
drv_ls[8] += vee_ls
c_drv_ls_dec_pri = C_0805(value="100nF")
c_drv_ls_dec_pri[1] += drv_ls[1]
c_drv_ls_dec_pri[2] += gnd
c_drv_ls_dec_sec = C_0805(value="100nF")
c_drv_ls_dec_sec[1] += vdd_ls
c_drv_ls_dec_sec[2] += gnd_ls

# --- MOSFETs ---
q_hs = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

q_hs[1] += vin
rg_hs = R_0805(value="10")
drv_hs[6] += rg_hs[1]
rg_hs[2] += q_hs[4]
q_hs[3] += gnd_hs
drv_hs[7] += gnd_hs
q_hs[2] += sw_node

q_ls[1] += sw_node
rg_ls = R_0805(value="10")
drv_ls[6] += rg_ls[1]
rg_ls[2] += q_ls[4]
q_ls[3] += gnd_ls
drv_ls[7] += gnd_ls
r_shunt = R_0805(value="0.01")
q_ls[2] += r_shunt[1]
r_shunt[2] += pgnd

# --- Output Filter ---
l_out = L_power(value="100uH")
l_out[1,2,3,4,5,6] += sw_node
l_out[7,8,9,10,11,12] += vout
c_out_film = C_film(value="1uF")
c_out_film[1] += vout
c_out_film[2] += pgnd

# --- Current Sensing ---
u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
u_ina[6] += vdd_5v
u_ina[2, 4] += gnd
u_ina[8] += r_shunt[1]
u_ina[1] += sense_gnd # Use dedicated net to avoid role conflict
u_ina[7] += gnd
u_ina[3] += gnd
u_ina[5] += curr_sense_out
c_ina_dec = C_0805(value="100nF")
c_ina_dec[1] += u_ina[6]
c_ina_dec[2] += gnd

# --- Final Ground Tie ---
# Connect all ground nets at a single point
pgnd += gnd
sense_gnd += pgnd

ERC()
