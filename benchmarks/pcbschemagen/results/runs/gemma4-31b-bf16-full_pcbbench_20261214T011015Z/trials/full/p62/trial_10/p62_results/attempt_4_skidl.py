from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
vdd_5v = Net("VDD_5V")
vdd_3v3 = Net("VDD_3V3")

# Isolated Domains
gnd_hs = Net("GND_HS")
gnd_ls = Net("GND_LS")
vdd_hs = Net("VDD_HS")
vee_hs = Net("VEE_HS")
vdd_ls = Net("VDD_LS")
vee_ls = Net("VEE_LS")

# Signal Nets
pwm_hs = Net("PWM_HS")
pwm_ls = Net("PWM_LS")
can_tx = Net("CAN_TX")
can_rx = Net("CAN_RX")
curr_sense_out = Net("CURR_SENSE_OUT")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- Power Supply (VIN to 5V) ---
reg = Part("test", "TPS54302", footprint="test:TPS54302")
reg[3] += vin
reg[1] += gnd
reg[2] += Net("SW_REG")
reg[4] += Net("FB_REG")
reg[5] += NC
reg[6] += Net("BOOT_REG")

# Feedback divider for 5V
rfb1 = R_0805(value="10k")
rfb2 = R_0805(value="2.2k")
reg[4] += rfb1[2]
rfb1[1] += vdd_5v
rfb2[1] += reg[4]
rfb2[2] += gnd

# Boot strap
c_boot = C_0805(value="100nF")
c_boot[1] += reg[6]
c_boot[2] += reg[2]

# Simplified 3.3V rail for MCU/CAN
# We connect the 3.3V net to the 5V net for logic purposes in this schematic
vdd_3v3 += vdd_5v 

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24] += vdd_3v3
mcu[36] += vdd_3v3
mcu[48] += vdd_3v3
mcu[23] += gnd
mcu[35] += gnd
mcu[47] += gnd
mcu[9] += vdd_3v3
mcu[8] += gnd
mcu[44] += gnd # BOOT0
mcu[29] += pwm_hs # PA8 -> High Side
mcu[30] += pwm_ls # PA9 -> Low Side
mcu[32] += can_rx # PA11
mcu[33] += can_tx # PA12
mcu[10] += curr_sense_out # PA0 ADC

# MCU Reset Pullup
r_rst = R_0805(value="10k")
mcu[7] += r_rst[1]
r_rst[2] += vdd_3v3

# MCU Decoupling
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vdd_3v3
c_dec1[2] += gnd
c_dec2 = C_0805(value="100nF")
c_dec2[1] += vdd_3v3
c_dec2[2] += gnd
c_dec3 = C_0805(value="100nF")
c_dec3[1] += vdd_3v3
c_dec3[2] += gnd

# --- CAN Transceiver ---
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[3] += vdd_3v3
can[2] += gnd
can[8] += gnd # High speed mode
can[1] += can_tx
can[4] += can_rx
can[7] += Net("CANH")
can[6] += Net("CANL")
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd_3v3
c_can_dec[2] += gnd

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

# Driver Decoupling
c_drv_p1 = C_0805(value="100nF")
c_drv_p1[1] += vdd_5v
c_drv_p1[2] += gnd
c_drv_hs = C_0805(value="100nF")
c_drv_hs[1] += vdd_hs
c_drv_hs[2] += gnd_hs
c_drv_ls = C_0805(value="100nF")
c_drv_ls[1] += vdd_ls
c_drv_ls[2] += gnd_ls

# --- Power Stage ---
q_hs = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High Side Connections
q_hs[1] += vin
rg_hs = R_0805(value="10")
drv_hs[6] += rg_hs[1]
rg_hs[2] += q_hs[4]
q_hs[3] += drv_hs[7] # Kelvin Source
q_hs[2] += Net("SW_NODE")

# Low Side Connections
q_ls[1] += Net("SW_NODE")
rg_ls = R_0805(value="10")
drv_ls[6] += rg_ls[1]
rg_ls[2] += q_ls[4]
q_ls[3] += drv_ls[7] # Kelvin Source
q_ls[2] += Net("SENSE_NODE")

# --- Output Filter ---
l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1] += Net("SW_NODE")
l_out[2] += Net("SW_NODE")
l_out[3] += Net("SW_NODE")
l_out[4] += Net("SW_NODE")
l_out[5] += Net("SW_NODE")
l_out[6] += Net("SW_NODE")
l_out[7] += vout
l_out[8] += vout
l_out[9] += vout
l_out[10] += vout
l_out[11] += vout
l_out[12] += vout

c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += Net("SENSE_NODE")

# --- Current Sensing ---
r_shunt = R_0805(value="10m")
r_shunt[1] += Net("SENSE_NODE")
r_shunt[2] += gnd

ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += vdd_5v
ina[2] += gnd
ina[4] += gnd
ina[8] += r_shunt[1]
ina[1] += r_shunt[2]
ina[7] += gnd
ina[3] += gnd
ina[5] += curr_sense_out
c_ina_dec = C_0805(value="100nF")
c_ina_dec[1] += vdd_5v
c_ina_dec[2] += gnd

# Final Ground Tie for System
Net("SENSE_NODE") += gnd

# Input/Output Bulk Caps
c_vin_bulk = C_film(value="10uF")
c_vin_bulk[1] += vin
c_vin_bulk[2] += gnd
c_vout_bulk = C_film(value="10uF")
c_vout_bulk[1] += vout
c_vout_bulk[2] += gnd

ERC()
