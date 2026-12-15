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

# Signals
pwm_hs = Net("PWM_HS")
pwm_ls = Net("PWM_LS")
can_tx = Net("CAN_TX")
can_rx = Net("CAN_RX")
curr_sense_out = Net("CURR_SENSE_OUT")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- Power Supply (VIN -> 3.3V) ---
u_reg = Part("test", "TPS54302", footprint="test:TPS54302")
u_reg[3] += vin
u_reg[1] += gnd
u_reg[5] += vdd_3v3 # EN tied to VDD for enable
# Boot capacitor instead of short
c_boot = C_0805(value="100nF")
c_boot[1] += u_reg[6]
c_boot[2] += u_reg[2]
# Feedback divider to set 3.3V
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vdd_3v3 += r_fb1[1]
r_fb1[2] += u_reg[4]
u_reg[4] += r_fb2[1]
r_fb2[2] += gnd

c_reg_in = C_0805(value="10uF")
c_reg_in[1] += vin
c_reg_in[2] += gnd
c_reg_out = C_0805(value="10uF")
c_reg_out[1] += vdd_3v3
c_reg_out[2] += gnd

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3 
mcu[8] += gnd     
mcu[7] += vdd_3v3 
mcu[44] += gnd    
mcu[29] += pwm_hs 
mcu[42] += pwm_ls 
mcu[33] += can_tx 
mcu[32] += can_rx 
mcu[10] += curr_sense_out 

unused_mcu = [1, 2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 30, 31, 34, 37, 38, 39, 40, 41, 43, 45, 46]
for pin in unused_mcu:
    mcu[pin] += NC

c_mcu_dec = C_0805(value="100nF")
c_mcu_dec[1] += vdd_3v3
c_mcu_dec[2] += gnd

# --- CAN Transceiver ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd 
u_can[1] += can_tx
u_can[4] += can_rx
u_can[7] += Net("CANH")
u_can[6] += Net("CANL")
u_can[5] += NC 
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd_3v3
c_can_dec[2] += gnd

# --- High Side Driver & Power ---
iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vdd_3v3 
iso_hs[2] += gnd
iso_hs[7] += vdd_hs
iso_hs[6] += gnd_hs
iso_hs[5] += vee_hs
c_iso_hs_dec = C_0805(value="100nF")
c_iso_hs_dec[1] += vdd_hs
c_iso_hs_dec[2] += gnd_hs

u_drv_hs = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_hs[1] += vdd_3v3
u_drv_hs[4] += gnd
u_drv_hs[5] += vdd_hs
u_drv_hs[7] += gnd_hs
u_drv_hs[8] += vee_hs
u_drv_hs[2] += pwm_hs
u_drv_hs[3] += gnd 
c_drv_hs_pri = C_0805(value="100nF")
c_drv_hs_pri[1] += vdd_3v3
c_drv_hs_pri[2] += gnd
c_drv_hs_sec = C_0805(value="100nF")
c_drv_hs_sec[1] += vdd_hs
c_drv_hs_sec[2] += gnd_hs

q_hs = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_hs[1] += vin
q_hs[2] += Net("SW_NODE")
q_hs[3] += gnd_hs 
rg_hs = R_0805(value="10")
u_drv_hs[6] += rg_hs[1]
rg_hs[2] += q_hs[4]

# --- Low Side Driver & Power ---
iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_ls[1] += vdd_3v3
iso_ls[2] += gnd
iso_ls[7] += vdd_ls
iso_ls[6] += gnd_ls
iso_ls[5] += vee_ls
c_iso_ls_dec = C_0805(value="100nF")
c_iso_ls_dec[1] += vdd_ls
c_iso_ls_dec[2] += gnd_ls

u_drv_ls = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_ls[1] += vdd_3v3
u_drv_ls[4] += gnd
u_drv_ls[5] += vdd_ls
u_drv_ls[7] += gnd_ls
u_drv_ls[8] += vee_ls
u_drv_ls[2] += pwm_ls
u_drv_ls[3] += gnd
c_drv_ls_pri = C_0805(value="100nF")
c_drv_ls_pri[1] += vdd_3v3
c_drv_ls_pri[2] += gnd
c_drv_ls_sec = C_0805(value="100nF")
c_drv_ls_sec[1] += vdd_ls
c_drv_ls_sec[2] += gnd_ls

q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_ls[1] += Net("SW_NODE")
q_ls[2] += Net("SENSE_PLUS")
q_ls[3] += gnd_ls 
rg_ls = R_0805(value="10")
u_drv_ls[6] += rg_ls[1]
rg_ls[2] += q_ls[4]

# --- Output Filter ---
l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1,2,3,4,5,6] += Net("SW_NODE")
l_out[7,8,9,10,11,12] += vout
c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += gnd

# --- Current Sensing ---
# Shunt resistor explicitly between IN+ and IN-
r_shunt = R_0805(value="10") 
r_shunt[1] += Net("SENSE_PLUS")
r_shunt[2] += Net("SENSE_MINUS")

u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
u_ina[6] += vdd_3v3
u_ina[2,4] += gnd
u_ina[8] += Net("SENSE_PLUS")
u_ina[1] += Net("SENSE_MINUS")
u_ina[7] += gnd
u_ina[3] += gnd
u_ina[5] += curr_sense_out
# Connect sense minus to system ground
Net("SENSE_MINUS") += gnd

c_ina_dec = C_0805(value="100nF")
c_ina_dec[1] += vdd_3v3
c_ina_dec[2] += gnd

ERC()
