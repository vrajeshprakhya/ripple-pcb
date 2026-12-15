from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")
vdd_5v = Net("VDD_5V")

# Isolated Domains
gnd_hs = Net("GND_HS")
gnd_ls = Net("GND_LS")
vdd_hs = Net("VDD_HS")
vdd_ls = Net("VDD_LS")
vee_hs = Net("VEE_HS")
vee_ls = Net("VEE_LS")

# Signal Nets
pwm_hs = Net("PWM_HS")
pwm_ls = Net("PWM_LS")
can_tx = Net("CAN_TX")
can_rx = Net("CAN_RX")
can_h = Net("CANH")
can_l = Net("CANL")
curr_sense_out = Net("CURR_SENSE_OUT")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_power = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")

# --- Power Supply (Auxiliary) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
u_buck[5] += NC
u_buck[6] += C_0805(value="1uF")[1]
C_0805(value="1uF")[2] += u_buck[2]
u_buck[2] += L_power(value="10uH")[1]
L_power(value="10uH")[2] += vdd_5v
C_0805(value="10uF")[1] += vdd_5v
C_0805(value="10uF")[2] += gnd
# Feedback divider for 5V (simplified)
u_buck[4] += R_0805(value="10k")[1]
R_0805(value="10k")[2] += R_0805(value="2.2k")[1]
R_0805(value="2.2k")[2] += gnd

# LDO for MCU 3.3V (represented as simple rail for brevity or using a divider/regulator)
# For this task, we assume a 3.3V rail derived from 5V
vdd_3v3 += vdd_5v # Simplified: assuming 3.3V regulator exists

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3
mcu[8] += gnd
mcu[44] += gnd # BOOT0
mcu[7] += vdd_3v3 # NRST pull-up
mcu[29] += pwm_hs # PA8
mcu[42] += pwm_ls # PB6
mcu[33] += can_tx # PA12
mcu[32] += can_rx # PA11
mcu[10] += curr_sense_out # PA0 (ADC)
# Decoupling
for p in [24, 36, 48]:
    c = C_0805(value="100nF")
    c[1] += mcu[p]
    c[2] += gnd

# --- CAN Transceiver ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd # High speed
u_can[1] += can_tx
u_can[4] += can_rx
u_can[7] += can_h
u_can[6] += can_l
C_0805(value="100nF")[1] += vdd_3v3
C_0805(value="100nF")[2] += gnd

# --- Isolated Gate Drivers & Power ---
# High Side
iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vdd_5v
iso_hs[2] += gnd
iso_hs[7] += vdd_hs
iso_hs[6] += gnd_hs
iso_hs[5] += vee_hs

drv_hs = Part("test", "UCC5390E", footprint="test:UCC5390E")
drv_hs[1] += vdd_5v
drv_hs[4] += gnd
drv_hs[2] += pwm_hs
drv_hs[3] += gnd
drv_hs[5] += vdd_hs
drv_hs[7] += gnd_hs
drv_hs[8] += vee_hs
C_0805(value="100nF")[1] += drv_hs[1]
C_0805(value="100nF")[2] += gnd

# Low Side
iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_ls[1] += vdd_5v
iso_ls[2] += gnd
iso_ls[7] += vdd_ls
iso_ls[6] += gnd_ls
iso_ls[5] += vee_ls

drv_ls = Part("test", "UCC5390E", footprint="test:UCC5390E")
drv_ls[1] += vdd_5v
drv_ls[4] += gnd
drv_ls[2] += pwm_ls
drv_ls[3] += gnd
drv_ls[5] += vdd_ls
drv_ls[7] += gnd_ls
drv_ls[8] += vee_ls
C_0805(value="100nF")[1] += drv_ls[1]
C_0805(value="100nF")[2] += gnd

# --- MOSFETs ---
q_hs = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# HS Connections
q_hs[1] += vin
rg_hs = R_0805(value="10")
drv_hs[6] += rg_hs[1]
rg_hs[2] += q_hs[4]
q_hs[3] += gnd_hs # Kelvin Source
drv_hs[7] += q_hs[3]
sw_node = Net("SW_NODE")
q_hs[2] += sw_node

# LS Connections
sw_node += q_ls[1]
rg_ls = R_0805(value="10")
drv_ls[6] += rg_ls[1]
rg_ls[2] += q_ls[4]
q_ls[3] += gnd_ls # Kelvin Source
drv_ls[7] += q_ls[3]
q_ls[2] += gnd # Power Source to GND

# --- Output Filter ---
l_out = L_power(value="100uH")
sw_node += l_out[1,2,3,4,5,6]
l_out[7,8,9,10,11,12] += vout
C_film(value="1uF")[1] += vout
C_film(value="1uF")[2] += gnd

# --- Current Sensing ---
# Shunt resistor on LS source (simplified: between q_ls[2] and gnd)
r_shunt = R_0805(value="0.01")
q_ls[2] += r_shunt[1]
r_shunt[2] += gnd

u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
u_ina[6] += vdd_5v
u_ina[2, 4] += gnd
u_ina[8] += r_shunt[1] # IN+
u_ina[1] += gnd         # IN-
u_ina[7] += gnd         # REF1
u_ina[3] += gnd         # REF2
u_ina[5] += curr_sense_out
C_0805(value="100nF")[1] += u_ina[6]
C_0805(value="100nF")[2] += gnd

ERC()
