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
can_tx = Net("CAN_TXD")
can_rx = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")
curr_sense_out = Net("CURR_SENSE")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- MCU and CAN ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[8] += gnd # VSSA
mcu[9] += vdd_3v3 # VDDA
mcu[44] += gnd # BOOT0
mcu[7] += vdd_3v3 # NRST (pull-up)

# CAN Transceiver
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_3v3
can_trv[2] += gnd
can_trv[8] += gnd # High speed mode
can_trv[1] += mcu[33] # MCU PA12 (CAN_TX) -> CAN_TXD
can_trv[4] += mcu[32] # CAN_RXD -> MCU PA11 (CAN_RX)
can_trv[7] += can_h
can_trv[6] += can_l

# --- Power Supply (3.3V for MCU) ---
# Assuming VIN is stepped down to a manageable voltage for TPS54302
# For this schematic, we treat TPS54302 as the local 3.3V regulator
reg = Part("test", "TPS54302", footprint="test:TPS54302")
reg[3] += vin # Simplified: in reality, a pre-regulator is needed for 200V
reg[1] += gnd
reg[4] += vdd_3v3 # Feedback simplified
reg[5] += NC
reg[6] += C_0805(value="100nF")[1]
C_0805(value="100nF")[2] += reg[2]

# MCU Decoupling
for p in [24, 36, 48]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += mcu[p]
    c_dec[2] += gnd

# --- Gate Drivers and Isolated Power ---
# High Side
iso_dc_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_dc_hs[1] += vdd_3v3 # Primary supply
iso_dc_hs[2] += gnd
iso_dc_hs[7] += vdd_hs
iso_dc_hs[6] += gnd_hs
iso_dc_hs[5] += vee_hs

drv_hs = Part("test", "UCC5390E", footprint="test:UCC5390E")
drv_hs[1] += vdd_3v3
drv_hs[4] += gnd
drv_hs[2] += mcu[29] # PA8 (TIM1_CH1)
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
drv_ls[2] += mcu[42] # PB6 (TIM4_CH1)
drv_ls[3] += gnd
drv_ls[5] += vdd_ls
drv_ls[7] += gnd_ls
drv_ls[8] += vee_ls

# Driver Decoupling
c_hs1 = C_0805(value="100nF"); c_hs1[1] += vdd_hs; c_hs1[2] += gnd_hs
c_ls1 = C_0805(value="100nF"); c_ls1[1] += vdd_ls; c_ls1[2] += gnd_ls

# --- Power Stage ---
q_hs = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High side connections
q_hs[1] += vin
rg_hs = R_0805(value="10")
drv_hs[6] += rg_hs[1]
rg_hs[2] += q_hs[4]
q_hs[3] += drv_hs[7] # Kelvin Source to GND2
q_hs[2] += gnd_hs    # Power Source

# Low side connections
q_ls[1] += q_hs[2] # Half-bridge node
rg_ls = R_0805(value="10")
drv_ls[6] += rg_ls[1]
rg_ls[2] += q_ls[4]
q_ls[3] += drv_ls[7] # Kelvin Source to GND2
q_ls[2] += gnd_ls    # Power Source

# --- Output Filter ---
l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1,2,3,4,5,6] += q_hs[2] # Switch node
l_out[7,8,9,10,11,12] += vout

c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += gnd_ls

# --- Current Sensing ---
shunt = R_0805(value="100") # Shunt resistor
gnd_ls += shunt[1]
shunt[2] += Net("SENSE_P")

ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += vdd_3v3
ina[2,4] += gnd
ina[8] += Net("SENSE_P")
ina[1] += gnd_ls
ina[7] += gnd
ina[3] += gnd
ina[5] += mcu[10] # PA0 (ADC_IN0)

ERC()
