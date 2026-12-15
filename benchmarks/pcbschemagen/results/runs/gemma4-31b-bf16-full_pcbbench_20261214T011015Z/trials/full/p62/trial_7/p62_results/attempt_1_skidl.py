from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")
pwm_hs = Net("PWM_HS")
pwm_ls = Net("PWM_LS")
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")
sw_node = Net("SW")
curr_sense_out = Net("CURR_SENSE_OUT")

# Ground Domains
gnd_hs = Net("GND_HS")
gnd_ls = Net("GND_LS")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# 1. Low Voltage Supply (TPS54302)
u_reg = Part("test", "TPS54302", footprint="test:TPS54302")
u_reg[3] += vin
u_reg[1] += gnd
u_reg[2] += vdd_3v3 # Simplified: using SW as Vout for this specific part context or assume internal reg
u_reg[5] += NC 
u_reg[6] += C_0805(value="100nF")[1]
C_0805(value="100nF")[1] += u_reg[6] # Boot cap
C_0805(value="100nF")[1] += vdd_3v3
C_0805(value="100nF")[2] += gnd

# 2. MCU (STM32F103C8T6)
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3 # VDD
mcu[23, 35, 47] += gnd     # VSS
mcu[9] += vdd_3v3          # VDDA
mcu[8] += gnd              # VSSA
mcu[44] += gnd             # BOOT0
mcu[7] += vdd_3v3          # NRST (pull-up)
mcu[29] += pwm_hs          # PA8 -> PWM HS
mcu[30] += pwm_ls          # PA9 -> PWM LS
mcu[33] += can_txd         # PA12 -> CAN_TX
mcu[32] += can_rxd         # PA11 -> CAN_RX
mcu[10] += curr_sense_out  # PA0 -> ADC_IN0
# Decoupling for MCU
for i in range(3):
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_3v3
    c_dec[2] += gnd

# 3. CAN Transceiver (SN65HVD230)
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd            # RS to GND for high speed
u_can[1] += can_txd
u_can[4] += can_rxd
u_can[7] += can_h
u_can[6] += can_l

# 4. Isolated Power Supplies (MGJ2D121505SC)
# High Side Power
iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vdd_3v3
iso_hs[2] += gnd
iso_hs[7] += Net("VCC2_HS")
iso_hs[6] += gnd_hs
iso_hs[5] += Net("VEE2_HS")

# Low Side Power
iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_ls[1] += vdd_3v3
iso_ls[2] += gnd
iso_ls[7] += Net("VCC2_LS")
iso_ls[6] += gnd_ls
iso_ls[5] += Net("VEE2_LS")

# 5. Gate Drivers (UCC5390E)
# High Side Driver
drv_hs = Part("test", "UCC5390E", footprint="test:UCC5390E")
drv_hs[1] += vdd_3v3
drv_hs[4] += gnd
drv_hs[2] += pwm_hs
drv_hs[3] += gnd
drv_hs[5] += Net("VCC2_HS")
drv_hs[7] += gnd_hs
drv_hs[8] += Net("VEE2_HS")
C_0805(value="100nF")[1] += Net("VCC2_HS")
C_0805(value="100nF")[2] += gnd_hs

# Low Side Driver
drv_ls = Part("test", "UCC5390E", footprint="test:UCC5390E")
drv_ls[1] += vdd_3v3
drv_ls[4] += gnd
drv_ls[2] += pwm_ls
drv_ls[3] += gnd
drv_ls[5] += Net("VCC2_LS")
drv_ls[7] += gnd_ls
drv_ls[8] += Net("VEE2_LS")
C_0805(value="100nF")[1] += Net("VCC2_LS")
C_0805(value="100nF")[2] += gnd_ls

# 6. MOSFETs (IMZA65R015M2H)
q_hs = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High Side Connections
q_hs[1] += vin
q_hs[2] += sw_node
q_hs[3] += gnd_hs # Kelvin Source
rg_hs = R_0805(value="10")
drv_hs[6] += rg_hs[1]
rg_hs[2] += q_hs[4]

# Low Side Connections
q_ls[1] += sw_node
q_ls[2] += gnd # Power source to GND
q_ls[3] += gnd_ls # Kelvin Source
rg_ls = R_0805(value="10")
drv_ls[6] += rg_ls[1]
rg_ls[2] += q_ls[4]

# 7. Output Filter
l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1,2,3,4,5,6] += sw_node
l_out[7,8,9,10,11,12] += vout
c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += gnd

# 8. Current Sensing (INA240A1)
# Shunt resistor between q_ls[2] and GND
r_shunt = R_0805(value="10m") # Low value shunt
q_ls[2] += r_shunt[1]
r_shunt[2] += gnd

u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
u_ina[6] += vdd_3v3
u_ina[2, 4] += gnd
u_ina[8] += r_shunt[1] # IN+
u_ina[1] += r_shunt[2] # IN-
u_ina[7] += gnd        # REF1
u_ina[3] += gnd        # REF2
u_ina[5] += curr_sense_out

ERC()
