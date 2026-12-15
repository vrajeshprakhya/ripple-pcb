from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")

# Isolated domains
gnd_hs = Net("GND_HS")
gnd_ls = Net("GND_LS")
vdd_hs = Net("VDD_HS")
vdd_ls = Net("VDD_LS")
vee_hs = Net("VEE_HS")
vee_ls = Net("VEE_LS")

# Control signals
pwm_hi = Net("PWM_HI")
pwm_lo = Net("PWM_LO")
can_tx_net = Net("CAN_TXD")
can_rx_net = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")
curr_sense_out = Net("CURR_SENSE")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[8] += gnd # VSSA
mcu[9] += vdd_3v3 # VDDA
mcu[44] += gnd # BOOT0
mcu[7] += vdd_3v3 # NRST
mcu[1] += vdd_3v3 # VBAT

# Signal assignments
mcu[29] += pwm_hi       # PA8 -> PWM High Side
mcu[42] += pwm_lo       # PB6 -> PWM Low Side
mcu[33] += can_tx_net   # PA12 -> CAN TX
mcu[32] += can_rx_net   # PA11 -> CAN RX
mcu[10] += curr_sense_out # PA0 -> Current Sense

# Mark all other MCU pins as NC
unused_mcu = [2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 30, 31, 34, 37, 38, 39, 40, 41, 43, 45, 46]
for pin in unused_mcu:
    mcu[pin] += NC

# --- CAN Transceiver ---
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_3v3
can_trv[2] += gnd
can_trv[8] += gnd # High speed mode
can_trv[1] += can_tx_net
can_trv[4] += can_rx_net
can_trv[7] += can_h
can_trv[6] += can_l
can_trv[5] += NC # VREF

# --- Power Supply (3.3V) ---
reg = Part("test", "TPS54302", footprint="test:TPS54302")
reg[3] += vin 
reg[1] += gnd
reg[4] += vdd_3v3 # Feedback (simplified)
reg[5] += NC
# Boot strap
c_boot = C_0805(value="100nF")
c_boot[1] += reg[6]
c_boot[2] += reg[2]

# MCU Decoupling
for p in [24, 36, 48]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += mcu[p]
    c_dec[2] += gnd

# --- Gate Drivers and Isolated Power ---
# High Side
iso_dc_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_dc_hs[1] += vdd_3v3
iso_dc_hs[2] += gnd
iso_dc_hs[7] += vdd_hs
iso_dc_hs[6] += gnd_hs
iso_dc_hs[5] += vee_hs

drv_hs = Part("test", "UCC5390E", footprint="test:UCC5390E")
drv_hs[1] += vdd_3v3
drv_hs[4] += gnd
drv_hs[2] += pwm_hi
drv_hs[3] += gnd
drv_hs[5] += vdd_hs
drv_hs[7] += gnd_hs
drv_hs[8] += vee_hs

# Low Side
iso_dc_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_dc_ls[1] += vdd_3v3
iso_dc_ls[2] += gnd
iso_dc_ls[7] += vdd_ls
iso_dc_ls[6] += gnd_ls
iso_dc_ls[5] += vee_ls

drv_ls = Part("test", "UCC5390E", footprint="test:UCC5390E")
drv_ls[1] += vdd_3v3
drv_ls[4] += gnd
drv_ls[2] += pwm_lo
drv_ls[3] += gnd
drv_ls[5] += vdd_ls
drv_ls[7] += gnd_ls
drv_ls[8] += vee_ls

# Driver Decoupling - Fixed explicit pin connections
c_hs_dec = C_0805(value="100nF")
c_hs_dec[1] += vdd_hs
c_hs_dec[2] += gnd_hs

c_ls_dec = C_0805(value="100nF")
c_ls_dec[1] += vdd_ls
c_ls_dec[2] += gnd_ls

# --- Power Stage ---
q_hs = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High side
q_hs[1] += vin
rg_hs = R_0805(value="10")
drv_hs[6] += rg_hs[1]
rg_hs[2] += q_hs[4]
q_hs[3] += drv_hs[7] # Kelvin Source
q_hs[2] += gnd_hs    # Power Source

# Low side
q_ls[1] += q_hs[2] # Switch node
rg_ls = R_0805(value="10")
drv_ls[6] += rg_ls[1]
rg_ls[2] += q_ls[4]
q_ls[3] += drv_ls[7] # Kelvin Source
q_ls[2] += gnd_ls    # Power Source

# --- Output Filter ---
l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1,2,3,4,5,6] += q_hs[2] 
l_out[7,8,9,10,11,12] += vout

c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += gnd_ls

# --- Current Sensing ---
shunt = R_0805(value="100")
gnd_ls += shunt[1]
sense_p = Net("SENSE_P")
shunt[2] += sense_p

ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += vdd_3v3
ina[2,4] += gnd
ina[8] += sense_p
ina[1] += gnd_ls
ina[7] += gnd
ina[3] += gnd
ina[5] += curr_sense_out

ERC()
