from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND") # Primary System Ground
vdd_5v = Net("VDD_5V")
vdd_3v3 = Net("VDD_3V3")

# Isolation Domains (Strictly separated)
gnd_hs = Net("GND_HS") # High-side Driver Return
gnd_ls = Net("GND_LS") # Low-side Driver Return
vdd_drv_hs = Net("VDD_DRV_HS")
vee_drv_hs = Net("VEE_DRV_HS")
vdd_drv_ls = Net("VDD_DRV_LS")
vee_drv_ls = Net("VEE_DRV_LS")

# Power Path Nets
sw_node = Net("SW_NODE")
pwr_gnd = Net("PWR_GND") # Power return path

# Signal Nets
pwm_hs = Net("PWM_HS")
pwm_ls = Net("PWM_LS")
can_tx = Net("CAN_TX")
can_rx = Net("CAN_RX")
can_h = Net("CANH")
can_l = Net("CANL")
curr_sense_out = Net("CURR_SENSE_OUT")
sense_p = Net("SENSE_P")
sense_m = Net("SENSE_M")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_power = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")

# --- Power Supply (TPS54302) ---
u_reg = Part("test", "TPS54302", footprint="test:TPS54302")
u_reg[3] += vin
u_reg[1] += gnd
u_reg[5] += NC 
u_reg[2] += Net("SW_REG")
# Decoupling on buck_vin
c_vin_reg = C_film(value="1uF")
c_vin_reg[1] += vin
c_vin_reg[2] += gnd

r_fb1 = R_0805(value="5.2k")
r_fb2 = R_0805(value="1k")
u_reg[4] += r_fb1[2]
r_fb1[1] += vdd_5v
r_fb2[1] += u_reg[4]
r_fb2[2] += gnd
c_boot = C_0805(value="100nF")
c_boot[1] += u_reg[6]
c_boot[2] += u_reg[2]
c_out_reg = C_0805(value="10uF")
c_out_reg[1] += vdd_5v
c_out_reg[2] += gnd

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

mcu_unused = [1, 2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 30, 31, 34, 37, 38, 39, 40, 41, 43, 45, 46]
for pin in mcu_unused:
    mcu[pin] += NC

for p in [24, 36, 48]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_3v3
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
u_can[5] += NC 

# --- Isolated Power Supplies ---
iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vdd_5v
iso_hs[2] += gnd
iso_hs[7] += vdd_drv_hs
iso_hs[6] += gnd_hs
iso_hs[5] += vee_drv_hs

iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_ls[1] += vdd_5v
iso_ls[2] += gnd
iso_ls[7] += vdd_drv_ls
iso_ls[6] += gnd_ls
iso_ls[5] += vee_drv_ls

# --- Gate Drivers ---
u_drv_hs = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_hs[1] += vdd_5v
u_drv_hs[4] += gnd
u_drv_hs[2] += pwm_hs
u_drv_hs[3] += gnd 
u_drv_hs[5] += vdd_drv_hs
u_drv_hs[7] += gnd_hs
u_drv_hs[8] += vee_drv_hs

u_drv_ls = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_ls[1] += vdd_5v
u_drv_ls[4] += gnd
u_drv_ls[2] += pwm_ls
u_drv_ls[3] += gnd 
u_drv_ls[5] += vdd_drv_ls
u_drv_ls[7] += gnd_ls
u_drv_ls[8] += vee_drv_ls

# Driver Decoupling
C_0805(value="100nF")[1, 2] += vdd_drv_hs, gnd_hs
C_0805(value="100nF")[1, 2] += vdd_drv_ls, gnd_ls

# --- Power Stage (SiC MOSFETs) ---
q_hs = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

q_hs[1] += vin
r_gate_hs = R_0805(value="10")
u_drv_hs[6] += r_gate_hs[1]
r_gate_hs[2] += q_hs[4]
q_hs[3] += gnd_hs # Kelvin Source
q_hs[2] += sw_node 

q_ls[1] += sw_node
r_gate_ls = R_0805(value="10")
u_drv_ls[6] += r_gate_ls[1]
r_gate_ls[2] += q_ls[4]
q_ls[3] += gnd_ls # Kelvin Source
q_ls[2] += pwr_gnd # Power Source

l_out = L_power(value="10uH")
l_out[1,2,3,4,5,6] += sw_node
l_out[7,8,9,10,11,12] += vout
c_out = C_film(value="10uF")
c_out[1] += vout
c_out[2] += pwr_gnd

# --- Current Sensing ---
r_shunt = R_0805(value="10m")
r_shunt[1] += pwr_gnd
r_shunt[2] += sense_p

u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
u_ina[6] += vdd_5v
u_ina[2, 4] += gnd
u_ina[8] += sense_p
u_ina[1] += sense_m
r_shunt_m = R_0805(value="0") # Bridge to complete the shunt path
r_shunt_m[1] += sense_m
r_shunt_m[2] += pwr_gnd
u_ina[7] += gnd
u_ina[3] += gnd
u_ina[5] += curr_sense_out

# --- Final Grounding ---
# Pwr_gnd is the system power return, tied to primary GND
pwr_gnd += gnd 

ERC()
