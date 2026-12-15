from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
vdd_5v = Net("VDD_5V")
vdd_3v3 = Net("VDD_3V3")

# MCU and CAN signals
pwm_hs = Net("PWM_HS")
pwm_ls = Net("PWM_LS")
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")
curr_sense_out = Net("CURR_SENSE_OUT")

# Isolated Domains
gnd_hs = Net("GND_HS")
gnd_ls = Net("GND_LS")
vdd_hs = Net("VDD_HS")
vee_hs = Net("VEE_HS")
vdd_ls = Net("VDD_LS")
vee_ls = Net("VEE_LS")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- Auxiliary Power (VIN -> 5V) ---
u_reg = Part("test", "TPS54302", footprint="test:TPS54302")
u_reg[3] += vin
u_reg[1] += gnd
u_reg[5] += NC # EN floating
u_reg[6] += Net("BOOT") # Bootstrap cap handled internally or simple cap
u_reg[2] += vdd_5v # SW node as output for simple buck
# Feedback divider for 5V (approx)
rfb1 = R_0805(value="10k")
rfb2 = R_0805(value="2.2k")
vdd_5v += rfb1[1]
rfb1[2] += u_reg[4]
u_reg[4] += rfb2[1]
rfb2[2] += gnd

# 5V to 3.3V for MCU (Simple LDO or divider assumed, here using a cap for simplicity as part of VDD_3V3)
# In a real design, an LDO would be here. We'll treat vdd_3v3 as available from vdd_5v for this logic.
vdd_3v3 += vdd_5v 

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[8] += vdd_3v3 # VDDA
mcu[9] += gnd     # VSSA
mcu[44] += gnd    # BOOT0
mcu[7] += vdd_3v3 # NRST pullup
mcu[29] += pwm_hs # PA8 -> PWM HS
mcu[42] += pwm_ls # PB6 -> PWM LS
mcu[33] += can_txd # PA12 -> CAN TX
mcu[32] += can_rxd # PA11 -> CAN RX
mcu[10] += curr_sense_out # PA0 -> ADC

# Decoupling for MCU
c_mcu1 = C_0805(value="100nF")
c_mcu1[1] += vdd_3v3
c_mcu1[2] += gnd

# --- CAN Transceiver ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd # High speed
u_can[1] += can_txd
u_can[4] += can_rxd
u_can[7] += can_h
u_can[6] += can_l

# --- Isolated Power for Drivers ---
# High Side DC/DC
iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vdd_5v
iso_hs[2] += gnd
iso_hs[7] += vdd_hs
iso_hs[6] += gnd_hs
iso_hs[5] += vee_hs

# Low Side DC/DC
iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_ls[1] += vdd_5v
iso_ls[2] += gnd
iso_ls[7] += vdd_ls
iso_ls[6] += gnd_ls
iso_ls[5] += vee_ls

# --- Gate Drivers ---
# High Side Driver
u_drv_hs = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_hs[1] += vdd_5v
u_drv_hs[4] += gnd
u_drv_hs[2] += pwm_hs
u_drv_hs[3] += gnd
u_drv_hs[5] += vdd_hs
u_drv_hs[7] += gnd_hs
u_drv_hs[8] += vee_hs

# Low Side Driver
u_drv_ls = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_ls[1] += vdd_5v
u_drv_ls[4] += gnd
u_drv_ls[2] += pwm_ls
u_drv_ls[3] += gnd
u_drv_ls[5] += vdd_ls
u_drv_ls[7] += gnd_ls
u_drv_ls[8] += vee_ls

# Decoupling for drivers
c_hs_dec = C_0805(value="100nF")
c_hs_dec[1] += vdd_hs
c_hs_dec[2] += gnd_hs

c_ls_dec = C_0805(value="100nF")
c_ls_dec[1] += vdd_ls
c_ls_dec[2] += gnd_ls

# --- Power Stage ---
q_hs = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High Side Connections
q_hs[1] += vin
q_hs[2] += Net("SW_NODE")
q_hs[3] += gnd_hs # Kelvin Source
rg_hs = R_0805(value="10")
u_drv_hs[6] += rg_hs[1]
rg_hs[2] += q_hs[4]
u_drv_hs[7] += q_hs[3] # Driver GND2 to Kelvin Source

# Low Side Connections
q_ls[1] += Net("SW_NODE")
q_ls[2] += gnd
q_ls[3] += gnd_ls # Kelvin Source
rg_ls = R_0805(value="10")
u_drv_ls[6] += rg_ls[1]
rg_ls[2] += q_ls[4]
u_drv_ls[7] += q_ls[3] # Driver GND2 to Kelvin Source
gnd_ls += gnd # Low side isolated ground is tied to system ground

# Output Filter
l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1,2,3,4,5,6] += Net("SW_NODE")
l_out[7,8,9,10,11,12] += vout

c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += gnd

# --- Current Sensing ---
# Shunt resistor
r_shunt = R_0805(value="47") # Low value for current sense
vout += r_shunt[1]
r_shunt[2] += Net("SENSE_LOW")

u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
u_ina[6] += vdd_5v
u_ina[2,4] += gnd
u_ina[8] += vout
u_ina[1] += Net("SENSE_LOW")
u_ina[7] += gnd # REF1
u_ina[3] += gnd # REF2
u_ina[5] += curr_sense_out

ERC()
