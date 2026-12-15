from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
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
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")
curr_sense_out = Net("CURR_SENSE_OUT")
sw_node = Net("SW_NODE")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_power = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")

# --- Power Supply (3.3V for MCU) ---
u_reg = Part("test", "TPS54302", footprint="test:TPS54302")
u_reg[3] += vin
u_reg[1] += gnd
u_reg[2] += Net("SW_REG")
u_reg[5] += vdd_3v3 # Tie EN to VDD to ensure enabled
u_reg[6] += Net("BOOT_REG")

# VIN Decoupling for TPS54302
c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd

# Output filter for 3.3V
l_reg = L_0805(value="4.7uH")
u_reg[2] += l_reg[1]
l_reg[2] += vdd_3v3
c_reg_out = C_0805(value="10uF")
c_reg_out[1] += vdd_3v3
c_reg_out[2] += gnd

# Feedback divider
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="47k")
u_reg[4] += r_fb1[2]
r_fb1[1] += vdd_3v3
r_fb2[1] += u_reg[4]
r_fb2[2] += gnd

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24] += vdd_3v3
mcu[36] += vdd_3v3
mcu[48] += vdd_3v3
mcu[23] += gnd
mcu[35] += gnd
mcu[47] += gnd
mcu[9] += vdd_3v3 # VDDA
mcu[8] += gnd     # VSSA
mcu[7] += vdd_3v3 # NRST pullup
mcu[44] += gnd    # BOOT0

# MCU Decoupling (Required: 1 per VDD pin)
for pin in [24, 36, 48]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_3v3
    c_dec[2] += gnd

mcu[29] += pwm_hs # PA8
mcu[42] += pwm_ls # PB6
mcu[33] += can_txd # PA12
mcu[32] += can_rxd # PA11
mcu[10] += curr_sense_out # PA0 (ADC)
mcu[1, 2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 30, 31, 34, 37, 38, 39, 40, 41, 43, 45, 46] += NC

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

# --- Isolated Gate Drivers & Power ---
# High Side Power
iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vdd_3v3
iso_hs[2] += gnd
iso_hs[7] += vdd_hs
iso_hs[6] += gnd_hs
iso_hs[5] += vee_hs

u_drv_hs = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_hs[1] += vdd_3v3
u_drv_hs[4] += gnd
u_drv_hs[2] += pwm_hs
u_drv_hs[3] += NC
u_drv_hs[5] += vdd_hs
u_drv_hs[7] += gnd_hs
u_drv_hs[8] += vee_hs

# Low Side Power
iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_ls[1] += vdd_3v3
iso_ls[2] += gnd
iso_ls[7] += vdd_ls
iso_ls[6] += gnd_ls
iso_ls[5] += vee_ls

u_drv_ls = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_ls[1] += vdd_3v3
u_drv_ls[4] += gnd
u_drv_ls[2] += pwm_ls
u_drv_ls[3] += NC
u_drv_ls[5] += vdd_ls
u_drv_ls[7] += gnd_ls
u_drv_ls[8] += vee_ls

# Decoupling for drivers
C_0805(value="100nF")[1] += vdd_hs
C_0805(value="100nF")[2] += gnd_hs
C_0805(value="100nF")[1] += vdd_ls
C_0805(value="100nF")[2] += gnd_ls

# --- MOSFETs ---
q_hs = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High Side
q_hs[1] += vin
q_hs[2] += sw_node
q_hs[3] += gnd_hs # Kelvin Source (isolated)
u_drv_hs[7] += q_hs[3] # Driver GND2 -> KS
r_gate_hs = R_0805(value="10")
u_drv_hs[6] += r_gate_hs[1]
r_gate_hs[2] += q_hs[4]

# Low Side
q_ls[1] += sw_node
q_ls[3] += gnd_ls # Kelvin Source (isolated)
u_drv_ls[7] += q_ls[3] # Driver GND2 -> KS
r_gate_ls = R_0805(value="10")
u_drv_ls[6] += r_gate_ls[1]
r_gate_ls[2] += q_ls[4]

# --- Current Sensing Path ---
# Power source of LS MOSFET connects to Shunt
# Shunt is between q_ls[2] and gnd
r_shunt = R_0805(value="10m")
q_ls[2] += r_shunt[1]
r_shunt[2] += gnd

u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
u_ina[6] += vdd_3v3
u_ina[2, 4] += gnd
u_ina[8] += r_shunt[1] # IN+ (Supply side of shunt)
u_ina[1] += r_shunt[2] # IN- (Load side of shunt)
u_ina[7] += gnd
u_ina[3] += gnd
u_ina[5] += curr_sense_out

# Since it is a synchronous buck, the low-side power return is GND
# However, the driver needs its own isolated reference gnd_ls
# We tie gnd_ls to the source of the MOSFET for the driver reference
q_ls[2] += gnd_ls 

# --- Output Filter ---
l_out = L_power(value="100uH")
l_out[1,2,3,4,5,6] += sw_node
l_out[7,8,9,10,11,12] += vout
c_out = C_film(value="10uF")
c_out[1] += vout
c_out[2] += gnd

ERC()
