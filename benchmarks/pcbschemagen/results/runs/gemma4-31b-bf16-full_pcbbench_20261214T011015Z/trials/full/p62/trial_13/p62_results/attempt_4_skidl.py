from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
vdd_5v = Net("VDD_5V")
vdd_3v3 = Net("VDD_3V3")

gnd_hs = Net("GND_HS")
gnd_ls = Net("GND_LS")
vdd_hs = Net("VDD_HS")
vee_hs = Net("VEE_HS")
vdd_ls = Net("VDD_LS")
vee_ls = Net("VEE_LS")

pwm_hs = Net("PWM_HS")
pwm_ls = Net("PWM_LS")
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")
curr_sense_out = Net("CURR_SENSE_OUT")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- Power Supply (VIN -> 5V) ---
u_reg = Part("test", "TPS54302", footprint="test:TPS54302")
# Input and Decoupling
u_reg[3] += vin
c_vin = C_0805(value="10uF")
c_vin[1] += vin
c_vin[2] += gnd
u_reg[1] += gnd
u_reg[5] += NC

# Boot cap
c_boot = C_0805(value="0.1uF")
c_boot[1] += u_reg[6]
c_boot[2] += u_reg[2]

# Output Filter (SW -> L -> C -> VDD_5V)
l_reg = Part("test", "L", value="4.7uH", footprint="test:L_0805")
u_reg[2] += l_reg[1]
l_reg[2] += vdd_5v
c_reg_out = C_0805(value="10uF")
c_reg_out[1] += vdd_5v
c_reg_out[2] += gnd

# Feedback divider
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="4.7k")
u_reg[4] += r_fb1[1]
r_fb1[2] += r_fb2[1]
r_fb2[2] += gnd

# MCU Power (3.3V) - Simplified rail
vdd_3v3 += vdd_5v

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3
mcu[8] += gnd
mcu[44] += gnd 
mcu[7] += vdd_3v3 
mcu[29] += pwm_hs 
mcu[42] += pwm_ls 
mcu[33] += can_txd 
mcu[32] += can_rxd 
mcu[10] += curr_sense_out 
# All other pins NC
mcu[1, 2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 30, 31, 34, 37, 38, 39, 40, 41, 43, 45, 46] += NC

c_mcu1 = C_0805(value="100nF")
c_mcu1[1] += vdd_3v3
c_mcu1[2] += gnd

# --- CAN Transceiver ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd
u_can[1] += can_txd
u_can[4] += can_rxd
u_can[7] += can_h
u_can[6] += can_l
u_can[5] += NC

# --- Isolated Power for Drivers ---
iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vdd_5v
iso_hs[2] += gnd
iso_hs[7] += vdd_hs
iso_hs[6] += gnd_hs
iso_hs[5] += vee_hs

iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_ls[1] += vdd_5v
iso_ls[2] += gnd
iso_ls[7] += vdd_ls
iso_ls[6] += gnd_ls
iso_ls[5] += vee_ls

# --- Gate Drivers ---
u_drv_hs = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_hs[1] += vdd_5v
u_drv_hs[4] += gnd
u_drv_hs[2] += pwm_hs
u_drv_hs[3] += gnd
u_drv_hs[5] += vdd_hs
u_drv_hs[7] += gnd_hs # Driver GND2
u_drv_hs[8] += vee_hs

u_drv_ls = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_ls[1] += vdd_5v
u_drv_ls[4] += gnd
u_drv_ls[2] += pwm_ls
u_drv_ls[3] += gnd
u_drv_ls[5] += vdd_ls
u_drv_ls[7] += gnd_ls # Driver GND2
u_drv_ls[8] += vee_ls

# --- Power Stage ---
q_hs = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High Side
q_hs[1] += vin
r_g_hs = R_0805(value="10")
u_drv_hs[6] += r_g_hs[1]
r_g_hs[2] += q_hs[4]
q_hs[3] += u_drv_hs[7] # Kelvin Source ONLY
q_hs[2] += gnd_hs # Power Source

# Low Side
sw_node = Net("SW_NODE")
q_ls[1] += sw_node
q_hs[2] += sw_node # High side source is the switch node
r_g_ls = R_0805(value="10")
u_drv_ls[6] += r_g_ls[1]
r_g_ls[2] += q_ls[4]
q_ls[3] += u_drv_ls[7] # Kelvin Source ONLY
# Low side source goes to shunt
source_ls = Net("SOURCE_LS")
q_ls[2] += source_ls

# Shunt Resistor for Current Sense
r_shunt = R_0805(value="0.01")
r_shunt[1] += source_ls
r_shunt[2] += gnd

# Output Filter
l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1,2,3,4,5,6] += sw_node
l_out[7,8,9,10,11,12] += vout

c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += gnd

# --- Current Sensing ---
u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
u_ina[6] += vdd_5v
u_ina[2,4] += gnd
u_ina[7,3] += gnd
u_ina[8] += source_ls # IN+
u_ina[1] += gnd       # IN-
u_ina[5] += curr_sense_out

# Final Decoupling
C_0805(value="100nF")[1] += vdd_hs
C_0805(value="100nF")[2] += gnd_hs
C_0805(value="100nF")[1] += vdd_ls
C_0805(value="100nF")[2] += gnd_ls

ERC()
