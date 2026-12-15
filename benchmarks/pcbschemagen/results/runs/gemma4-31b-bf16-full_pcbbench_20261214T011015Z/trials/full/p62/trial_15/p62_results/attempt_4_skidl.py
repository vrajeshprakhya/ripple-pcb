from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")

# Isolated Domains
gnd_hs = Net("GND_HS")
vdd_hs = Net("VDD_HS")
vee_hs = Net("VEE_HS")

gnd_ls = Net("GND_LS")
vdd_ls = Net("VDD_LS")
vee_ls = Net("VEE_LS")

# Signal Nets
pwm_hs = Net("PWM_HS")
pwm_ls = Net("PWM_LS")
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")
curr_sense_out = Net("CURR_SENSE_OUT")
sense_plus = Net("SENSE_PLUS")
sense_minus = Net("SENSE_MINUS")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47, 8] += gnd
mcu[44] += gnd # BOOT0
mcu[7] += vdd_3v3 # NRST
mcu[29] += pwm_hs # PA8
mcu[42] += pwm_ls # PB6
mcu[26] += can_txd # PB13
mcu[25] += can_rxd # PB12
mcu[10] += curr_sense_out # PA0 (ADC)
# Mark only existing pins as NC
mcu[1, 2, 3, 4, 5, 6, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 27, 28, 30, 31, 32, 33, 34, 37, 38, 39, 40, 41, 43, 45, 46] += NC

c_mcu1 = C_0805(value="100nF")
c_mcu1[1] += vdd_3v3
c_mcu1[2] += gnd

# --- Power Supply (3.3V) ---
reg = Part("test", "TPS54302", footprint="test:TPS54302")
reg[3] += vin
reg[1] += gnd
reg[2] += Net("SW_REG")
reg[5] += NC # EN floating defaults to enabled
reg[6] += Net("BOOT_REG")

# Feedback divider to avoid role conflict (VDD_3V3 is supply, FB is logic/analog)
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="47k")
vdd_3v3 += r_fb1[1]
r_fb1[2] += reg[4]
reg[4] += r_fb2[1]
r_fb2[2] += gnd

# Decoupling for buck_vin
c_vin_reg = C_0805(value="10uF")
c_vin_reg[1] += vin
c_vin_reg[2] += gnd

# --- CAN Transceiver ---
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_3v3
can_trv[2] += gnd
can_trv[1] += can_txd
can_trv[4] += can_rxd
can_trv[7] += can_h
can_trv[6] += can_l
can_trv[8] += gnd 
can_trv[5] += NC 
c_can1 = C_0805(value="100nF")
c_can1[1] += vdd_3v3
c_can1[2] += gnd

# --- Current Sense ---
ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += vdd_3v3
ina[2, 4] += gnd
ina[7, 3] += gnd 
ina[8] += sense_plus
ina[1] += sense_minus
ina[5] += curr_sense_out
c_ina1 = C_0805(value="100nF")
c_ina1[1] += vdd_3v3
c_ina1[2] += gnd

# Shunt resistor directly between sense pins
r_shunt = R_0805(value="10")
r_shunt[1] += sense_plus
r_shunt[2] += sense_minus

# --- High Side Drive ---
iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vdd_3v3
iso_hs[2] += gnd
iso_hs[7] += vdd_hs
iso_hs[6] += gnd_hs
iso_hs[5] += vee_hs
c_iso_hs = C_0805(value="100nF")
c_iso_hs[1] += vdd_hs
c_iso_hs[2] += gnd_hs

drv_hs = Part("test", "UCC5390E", footprint="test:UCC5390E")
drv_hs[1] += vdd_3v3
drv_hs[4] += gnd
drv_hs[2] += pwm_hs
drv_hs[3] += gnd
drv_hs[5] += vdd_hs
drv_hs[7] += gnd_hs
drv_hs[8] += vee_hs
c_drv_hs_sec = C_0805(value="100nF")
c_drv_hs_sec[1] += vdd_hs
c_drv_hs_sec[2] += gnd_hs

q_hs = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
rg_hs = R_0805(value="10")
drv_hs[6] += rg_hs[1]
rg_hs[2] += q_hs[4]
q_hs[1] += vin
q_hs[2] += Net("SW_NODE")
q_hs[3] += gnd_hs 
drv_hs[7] += q_hs[3] 

# --- Low Side Drive ---
iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_ls[1] += vdd_3v3
iso_ls[2] += gnd
iso_ls[7] += vdd_ls
iso_ls[6] += gnd_ls
iso_ls[5] += vee_ls
c_iso_ls = C_0805(value="100nF")
c_iso_ls[1] += vdd_ls
c_iso_ls[2] += gnd_ls

drv_ls = Part("test", "UCC5390E", footprint="test:UCC5390E")
drv_ls[1] += vdd_3v3
drv_ls[4] += gnd
drv_ls[2] += pwm_ls
drv_ls[3] += gnd
drv_ls[5] += vdd_ls
drv_ls[7] += gnd_ls
drv_ls[8] += vee_ls
c_drv_ls_sec = C_0805(value="100nF")
c_drv_ls_sec[1] += vdd_ls
c_drv_ls_sec[2] += gnd_ls

q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
rg_ls = R_0805(value="10")
drv_ls[6] += rg_ls[1]
rg_ls[2] += q_ls[4]
q_ls[1] += Net("SW_NODE")
q_ls[2] += sense_plus # Power path starts here
q_ls[3] += gnd_ls 
drv_ls[7] += q_ls[3] 

# --- Output Filter ---
l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1,2,3,4,5,6] += Net("SW_NODE")
l_out[7,8,9,10,11,12] += vout

c_out = Part("test", "C_film", footprint="test:C_film")
c_out[1] += vout
c_out[2] += sense_minus # Current sense return

ERC()
