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

# Control Nets
pwm_hs = Net("PWM_HS")
pwm_ls = Net("PWM_LS")
can_tx = Net("CAN_TX")
can_rx = Net("CAN_RX")
curr_sense_out = Net("CURR_SENSE_OUT")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- Power Supply (TPS54302) ---
u_reg = Part("test", "TPS54302", footprint="test:TPS54302")
u_reg[3] += vin
u_reg[1] += gnd
u_reg[5] += NC # EN floating = enabled
u_reg[6] += Net("BOOT") # Bootstrap
# Feedback divider for 3.3V (Assuming Vref ~ 0.8V: R1=10k, R2=3.3k approx)
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="4.7k")
u_reg[4] += r_fb1[2]
r_fb1[1] += vdd_3v3
r_fb2[1] += u_reg[4]
r_fb2[2] += gnd
# Output cap and inductor (simplified for buck regulator)
l_reg = Part("test", "L", value="10uH", footprint="test:L_0805")
u_reg[2] += l_reg[1]
l_reg[2] += vdd_3v3
c_reg = C_0805(value="10uF")
c_reg[1] += vdd_3v3
c_reg[2] += gnd

# --- MCU (STM32F103C8T6) ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3 # VDD
mcu[23, 35, 47] += gnd     # VSS
mcu[8] += gnd              # VSSA
mcu[9] += vdd_3v3          # VDDA
mcu[7] += vdd_3v3          # NRST (Pull-up)
mcu[44] += gnd             # BOOT0
mcu[29] += pwm_hs          # PA8 -> PWM HS
mcu[30] += pwm_ls          # PA9 -> PWM LS
mcu[10] += curr_sense_out  # PA0 -> ADC
mcu[26] += can_tx          # PB13 -> CAN TX
mcu[25] += can_rx          # PB12 -> CAN RX
# Unused pins
mcu[1, 2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 27, 28, 31, 32, 33, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46] += NC

# --- CAN Transceiver (SN65HVD230) ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd            # RS = High speed
u_can[1] += can_tx
u_can[4] += can_rx
u_can[7] += Net("CANH")
u_can[6] += Net("CANL")

# --- Isolated Gate Drivers & Power ---
# High Side
iso_dc_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_dc_hs[1] += vdd_3v3
iso_dc_hs[2] += gnd
iso_dc_hs[7] += vdd_hs
iso_dc_hs[6] += gnd_hs
iso_dc_hs[5] += vee_hs

u_drv_hs = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_hs[1] += vdd_3v3
u_drv_hs[4] += gnd
u_drv_hs[2] += pwm_hs
u_drv_hs[3] += gnd
u_drv_hs[5] += vdd_hs
u_drv_hs[7] += gnd_hs
u_drv_hs[8] += vee_hs

# Low Side
iso_dc_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_dc_ls[1] += vdd_3v3
iso_dc_ls[2] += gnd
iso_dc_ls[7] += vdd_ls
iso_dc_ls[6] += gnd_ls
iso_dc_ls[5] += vee_ls

u_drv_ls = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_ls[1] += vdd_3v3
u_drv_ls[4] += gnd
u_drv_ls[2] += pwm_ls
u_drv_ls[3] += gnd
u_drv_ls[5] += vdd_ls
u_drv_ls[7] += gnd_ls
u_drv_ls[8] += vee_ls

# --- Power Stage (SiC MOSFETs) ---
q_hs = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High Side Connections
r_gate_hs = R_0805(value="10")
u_drv_hs[6] += r_gate_hs[1]
r_gate_hs[2] += q_hs[4]
q_hs[1] += vin
q_hs[2] += Net("SW")
q_hs[3] += gnd_hs # Kelvin Source
u_drv_hs[7] += q_hs[3]

# Low Side Connections
r_gate_ls = R_0805(value="10")
u_drv_ls[6] += r_gate_ls[1]
r_gate_ls[2] += q_ls[4]
q_ls[1] += Net("SW")
q_ls[2] += gnd_ls
q_ls[3] += gnd_ls # Kelvin Source
u_drv_ls[7] += q_ls[3]
gnd_ls += gnd # Low side source is system ground

# --- Output Filter ---
l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1,2,3,4,5,6] += Net("SW")
l_out[7,8,9,10,11,12] += vout
c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += gnd

# --- Current Sensing (INA240A1) ---
# Shunt resistor between Q_LS Source and GND
r_shunt = R_0805(value="0.01")
q_ls[2] += r_shunt[1]
r_shunt[2] += gnd

u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
u_ina[6] += vdd_3v3
u_ina[2, 4] += gnd
u_ina[8] += q_ls[2] # IN+
u_ina[1] += gnd     # IN-
u_ina[7] += gnd     # REF1
u_ina[3] += gnd     # REF2
u_ina[5] += curr_sense_out

# --- Decoupling Capacitors ---
# MCU
c_mcu1 = C_0805(value="100nF")
c_mcu1[1] += vdd_3v3
c_mcu1[2] += gnd
# Drivers Primary
c_dp1 = C_0805(value="100nF")
c_dp1[1] += vdd_3v3
c_dp1[2] += gnd
# Drivers Secondary HS
c_ds_hs = C_0805(value="100nF")
c_ds_hs[1] += vdd_hs
c_ds_hs[2] += gnd_hs
# Drivers Secondary LS
c_ds_ls = C_0805(value="100nF")
c_ds_ls[1] += vdd_ls
c_ds_ls[2] += gnd_ls
# CAN
c_can = C_0805(value="100nF")
c_can[1] += vdd_3v3
c_can[2] += gnd

ERC()
