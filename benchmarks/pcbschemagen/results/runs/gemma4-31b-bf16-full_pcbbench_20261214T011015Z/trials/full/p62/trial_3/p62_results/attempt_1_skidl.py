from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
vdd_5v = Net("VDD_5V")
vdd_3v3 = Net("VDD_3V3")

# Control Nets
pwm_hs = Net("PWM_HS")
pwm_ls = Net("PWM_LS")
can_txd_net = Net("CAN_TXD")
can_rxd_net = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# Isolated Domains
gnd_hs = Net("GND_HS")
gnd_ls = Net("GND_LS")
vdd_drv_hs = Net("VDD_DRV_HS")
vdd_drv_ls = Net("VDD_DRV_LS")
vee_drv_hs = Net("VEE_DRV_HS")
vee_drv_ls = Net("VEE_DRV_LS")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- Auxiliary Power (TPS54302) ---
u_reg = Part("test", "TPS54302", footprint="test:TPS54302")
u_reg[3] += vin
u_reg[1] += gnd
u_reg[5] += NC # Enable floating
u_reg[6] += Net("BOOT_REG")
c_boot = C_0805(value="100nF")
c_boot[1] += u_reg[6]
c_boot[2] += u_reg[2]
u_reg[2] += vdd_5v # Simplified buck output for 5V
u_reg[4] += vdd_5v # Feedback simplified for template

# 3.3V LDO/Divider for MCU (Simplified as vdd_3v3)
vdd_3v3 += vdd_5v # In a real design, an LDO would be here

# --- MCU (STM32F103C8T6) ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[8] += vdd_3v3 # VDDA
mcu[9] += gnd     # VSSA
mcu[44] += gnd    # BOOT0
mcu[7] += vdd_3v3 # NRST pull-up
mcu[29] += pwm_hs # PA8 -> TIM1_CH1
mcu[30] += pwm_ls # PA9 -> TIM1_CH2 (mapped)
mcu[33] += can_txd_net # PA12 -> CAN_TX
mcu[32] += can_rxd_net # PA11 -> CAN_RX

# MCU Decoupling
for p in [24, 36, 48]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_3v3
    c_dec[2] += gnd

# --- CAN Transceiver (SN65HVD230) ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd # High speed mode
u_can[1] += can_txd_net
u_can[4] += can_rxd_net
u_can[7] += can_h
u_can[6] += can_l

# --- Isolated Power for Drivers ---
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

# --- Gate Drivers (UCC5390E) ---
# High Side
u_drv_hs = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_hs[1] += vdd_5v
u_drv_hs[4] += gnd
u_drv_hs[2] += pwm_hs
u_drv_hs[3] += gnd
u_drv_hs[5] += vdd_drv_hs
u_drv_hs[7] += gnd_hs
u_drv_hs[8] += vee_drv_hs

# Low Side
u_drv_ls = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_ls[1] += vdd_5v
u_drv_ls[4] += gnd
u_drv_ls[2] += pwm_ls
u_drv_ls[3] += gnd
u_drv_ls[5] += vdd_drv_ls
u_drv_ls[7] += gnd_ls
u_drv_ls[8] += vee_drv_ls

# Driver Decoupling
c_hs_dec = C_0805(value="100nF")
c_hs_dec[1] += vdd_drv_hs
c_hs_dec[2] += gnd_hs
c_ls_dec = C_0805(value="100nF")
c_ls_dec[1] += vdd_drv_ls
c_ls_dec[2] += gnd_ls

# --- Power Stage (SiC MOSFETs) ---
q_hs = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High Side Connections
q_hs[1] += vin
q_hs[2] += Net("SW_NODE")
q_hs[3] += gnd_hs # Kelvin Source
rg_hs = R_0805(value="10")
u_drv_hs[6] += rg_hs[1]
rg_hs[2] += q_hs[4]

# Low Side Connections
q_ls[1] += Net("SW_NODE")
q_ls[2] += gnd
q_ls[3] += gnd_ls # Kelvin Source
rg_ls = R_0805(value="10")
u_drv_ls[6] += rg_ls[1]
rg_ls[2] += q_ls[4]

# --- Buck Filter ---
l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1,2,3,4,5,6] += Net("SW_NODE")
l_out[7,8,9,10,11,12] += vout

c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += gnd

# --- Current Sensing (INA240A1) ---
u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
u_ina[6] += vdd_5v
u_ina[2,4] += gnd
u_ina[7,3] += gnd # REF pins
r_shunt = R_0805(value="10")
vin += r_shunt[1]
r_shunt[2] += u_ina[8] # IN+
u_ina[1] += Net("SENSE_LOW") # IN-
u_ina[5] += mcu[10] # Output to PA0 (ADC)

# Final decoupling for VIN
c_vin = C_film(value="10uF")
c_vin[1] += vin
c_vin[2] += gnd

ERC()
