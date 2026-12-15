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
sense_plus = Net("SENSE_PLUS")
sense_minus = Net("SENSE_MINUS")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- Auxiliary Power (VIN -> 5V -> 3.3V) ---
u_reg = Part("test", "TPS54302", footprint="test:TPS54302")
u_reg[3] += vin
u_reg[1] += gnd_pri
u_reg[5] += NC 
l_reg = Part("test", "L", value="10uH", footprint="test:L_0805")
u_reg[2] += l_reg[1]
l_reg[2] += vdd_5v

r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="2.2k")
vdd_5v += r_fb1[1]
r_fb1[2] += u_reg[4]
u_reg[4] += r_fb2[1]
r_fb2[2] += gnd_pri

c_boot = C_0805(value="100nF")
u_reg[6] += c_boot[1]
c_boot[2] += u_reg[2]

vdd_3v3 += vdd_5v 

C_vin_reg = C_0805(value="10uF")
C_vin_reg[1] += vin
C_vin_reg[2] += gnd_pri

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24] += vdd_3v3 # VDD_1
mcu[36] += vdd_3v3 # VDD_2
mcu[48] += vdd_3v3 # VDD_3
mcu[23] += gnd_pri # VSS_1
mcu[35] += gnd_pri # VSS_2
mcu[47] += gnd_pri # VSS_3
mcu[9] += vdd_3v3 # VDDA
mcu[8] += gnd_pri # VSSA
mcu[1] += vdd_3v3 # VBAT
mcu[7] += vdd_3v3 # NRST pullup
mcu[44] += gnd_pri # BOOT0

# Decoupling for each VDD pin
c_mcu1 = C_0805(value="100nF")
c_mcu1[1] += vdd_3v3
c_mcu1[2] += gnd_pri

c_mcu2 = C_0805(value="100nF")
c_mcu2[1] += vdd_3v3
c_mcu2[2] += gnd_pri

c_mcu3 = C_0805(value="100nF")
c_mcu3[1] += vdd_3v3
c_mcu3[2] += gnd_pri

# Signal Connections
mcu[29] += pwm_hs 
mcu[42] += pwm_ls 
mcu[33] += can_tx 
mcu[32] += can_rx 
mcu[10] += curr_sense_out 

unused_mcu = [2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 30, 31, 34, 37, 38, 39, 40, 41, 43, 45, 46]
for pin in unused_mcu:
    mcu[pin] += NC

# --- CAN Transceiver ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd_pri
u_can[8] += gnd_pri 
u_can[1] += can_tx
u_can[4] += can_rx
u_can[7] += can_h
u_can[6] += can_l
u_can[5] += NC 

# --- Isolated Power Supplies ---
iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vdd_5v
iso_hs[2] += gnd_pri
iso_hs[7] += vdd_hs
iso_hs[6] += gnd_hs
iso_hs[5] += vee_hs

iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_ls[1] += vdd_5v
iso_ls[2] += gnd_pri
iso_ls[7] += vdd_ls
iso_ls[6] += gnd_ls
iso_ls[5] += vee_ls

# --- Gate Drivers & MOSFETs ---
u_drv_hs = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_hs[1] += vdd_5v
u_drv_hs[4] += gnd_pri
u_drv_hs[2] += pwm_hs
u_drv_hs[3] += gnd_pri
u_drv_hs[5] += vdd_hs
u_drv_hs[7] += gnd_hs
u_drv_hs[8] += vee_hs

q_hs = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
rg_hs = R_0805(value="10")
u_drv_hs[6] += rg_hs[1]
rg_hs[2] += q_hs[4]
q_hs[3] += gnd_hs 
q_hs[1] += vin
q_hs[2] += Net("SW_NODE")

u_drv_ls = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_ls[1] += vdd_5v
u_drv_ls[4] += gnd_pri
u_drv_ls[2] += pwm_ls
u_drv_ls[3] += gnd_pri
u_drv_ls[5] += vdd_ls
u_drv_ls[7] += gnd_ls
u_drv_ls[8] += vee_ls

q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
rg_ls = R_0805(value="10")
u_drv_ls[6] += rg_ls[1]
rg_ls[2] += q_ls[4]
q_ls[3] += gnd_ls 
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
r_shunt = R_0805(value="10")
# Shunt connected between sense_plus and sense_minus
sense_plus += r_shunt[1]
r_shunt[2] += sense_minus

u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
u_ina[6] += vdd_5v
u_ina[2, 4] += gnd_pri
u_ina[8] += sense_plus
u_ina[1] += sense_minus
u_ina[7] += gnd_pri
u_ina[3] += gnd_pri
u_ina[5] += curr_sense_out

# Connect power return to the shunt
gnd_pow += sense_plus
sense_minus += gnd_pri

# --- Decoupling ---
C_hs_dec = C_0805(value="100nF")
C_hs_dec[1] += vdd_hs
C_hs_dec[2] += gnd_hs

C_ls_dec = C_0805(value="100nF")
C_ls_dec[1] += vdd_ls
C_ls_dec[2] += gnd_ls

ERC()
