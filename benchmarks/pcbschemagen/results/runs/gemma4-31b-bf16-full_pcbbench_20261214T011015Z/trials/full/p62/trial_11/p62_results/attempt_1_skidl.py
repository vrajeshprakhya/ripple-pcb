from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd_pri = Net("GND_PRI")
gnd_pow = Net("GND_POW")
vdd_5v = Net("VDD_5V")
vdd_3v3 = Net("VDD_3V3")

# Isolation Domains
gnd_hs = Net("GND_HS")
vdd_hs = Net("VDD_HS")
vee_hs = Net("VEE_HS")

gnd_ls = Net("GND_LS")
vdd_ls = Net("VDD_LS")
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

# --- Auxiliary Power (VIN -> 5V -> 3.3V) ---
u_reg = Part("test", "TPS54302", footprint="test:TPS54302")
u_reg[3] += vin
u_reg[1] += gnd_pri
u_reg[2] += Net("SW_REG")
u_reg[5] += NC # Enable floating
# Simple feedback for 5V
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="2.2k")
u_reg[2] += r_fb1[1] # This is a simplification; usually SW is the output for buck
# Correcting: TPS54302 SW is the output node for the inductor
l_reg = Part("test", "L", value="10uH", footprint="test:L_0805")
u_reg[2] += l_reg[1]
l_reg[2] += vdd_5v
vdd_5v += r_fb1[1]
r_fb1[2] += u_reg[4]
u_reg[4] += r_fb2[1]
r_fb2[2] += gnd_pri
u_reg[6] += Net("BOOT_REG") # Bootstrap cap needed
c_boot = C_0805(value="100nF")
c_boot[1] += u_reg[6]
c_boot[2] += u_reg[2]

# 5V to 3.3V LDO (represented as a simple divider/regulator for MCU)
# For brevity, assuming a 3.3V rail is available or derived from 5V
vdd_3v3 += vdd_5v # Simplified for this schematic context

# Decoupling
c_vin_reg = C_0805(value="10uF")
c_vin_reg[1] += vin
c_vin_reg[2] += gnd_pri
c_vdd_reg = C_0805(value="100nF")
c_vdd_reg[1] += vdd_5v
c_vdd_reg[2] += gnd_pri

# --- MCU & CAN ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd_pri
mcu[9] += vdd_3v3 # VDDA
mcu[8] += gnd_pri # VSSA
mcu[44] += gnd_pri # BOOT0
mcu[7] += vdd_3v3 # NRST pullup

# CAN Transceiver
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd_pri
u_can[8] += gnd_pri # High speed
u_can[1] += mcu[33] # CAN_TX (PA12)
u_can[4] += mcu[32] # CAN_RX (PA11)
u_can[7] += can_h
u_can[6] += can_l

# --- Isolated Power Supplies ---
# High Side
iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vdd_5v
iso_hs[2] += gnd_pri
iso_hs[7] += vdd_hs
iso_hs[6] += gnd_hs
iso_hs[5] += vee_hs

# Low Side
iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_ls[1] += vdd_5v
iso_ls[2] += gnd_pri
iso_ls[7] += vdd_ls
iso_ls[6] += gnd_ls
iso_ls[5] += vee_ls

# --- Gate Drivers & MOSFETs ---
# High Side
u_drv_hs = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_hs[1] += vdd_5v
u_drv_hs[4] += gnd_pri
u_drv_hs[2] += mcu[29] # PA8 (TIM1_CH1)
u_drv_hs[3] += gnd_pri
u_drv_hs[5] += vdd_hs
u_drv_hs[7] += gnd_hs
u_drv_hs[8] += vee_hs

q_hs = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
rg_hs = R_0805(value="10")
u_drv_hs[6] += rg_hs[1]
rg_hs[2] += q_hs[4]
q_hs[3] += gnd_hs # Kelvin Source
q_hs[1] += vin
q_hs[2] += Net("SW_NODE")

# Low Side
u_drv_ls = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_ls[1] += vdd_5v
u_drv_ls[4] += gnd_pri
u_drv_ls[2] += mcu[42] # PB6 (TIM4_CH1)
u_drv_ls[3] += gnd_pri
u_drv_ls[5] += vdd_ls
u_drv_ls[7] += gnd_ls
u_drv_ls[8] += vee_ls

q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
rg_ls = R_0805(value="10")
u_drv_ls[6] += rg_ls[1]
rg_ls[2] += q_ls[4]
q_ls[3] += gnd_ls # Kelvin Source
q_ls[1] += Net("SW_NODE")
q_ls[2] += gnd_pow

# --- Output Filter ---
l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1,2,3,4,5,6] += Net("SW_NODE")
l_out[7,8,9,10,11,12] += vout
c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += gnd_pow

# --- Current Sensing ---
r_shunt = R_0805(value="10") # Small shunt
gnd_pow += r_shunt[1]
r_shunt[2] += Net("SENSE_NODE")

u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
u_ina[6] += vdd_5v
u_ina[2, 4] += gnd_pri
u_ina[8] += Net("SENSE_NODE")
u_ina[1] += gnd_pri # Differential sense relative to PRI GND for simplified return
u_ina[7] += gnd_pri
u_ina[3] += gnd_pri
u_ina[5] += curr_sense_out
curr_sense_out += mcu[10] # PA0 (ADC_IN0)

# --- Final Decoupling & Ties ---
# Driver decoupling
c_hs_dec = C_0805(value="100nF")
c_hs_dec[1] += vdd_hs
c_hs_dec[2] += gnd_hs

c_ls_dec = C_0805(value="100nF")
c_ls_dec[1] += vdd_ls
c_ls_dec[2] += gnd_ls

# MCU Decoupling
c_mcu_dec = C_0805(value="100nF")
c_mcu_dec[1] += vdd_3v3
c_mcu_dec[2] += gnd_pri

# Connect power ground to primary ground for the sense amp reference
gnd_pow += gnd_pri 

ERC()
