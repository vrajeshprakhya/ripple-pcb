from skidl import *

# Nets
vin = Net("VIN")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")
pwm_h_a, pwm_l_a = Net("PWM_H_A"), Net("PWM_L_A")
pwm_h_b, pwm_l_b = Net("PWM_H_B"), Net("PWM_L_B")
pwm_h_c, pwm_l_c = Net("PWM_H_C"), Net("PWM_L_C")
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Auxiliary Supply (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
u_buck[5] += NC 
# Bootstrap Capacitor (Fixes SW vs BOOT role conflict)
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6] # BOOT
c_boot[2] += u_buck[2] # SW
# VIN Decoupling (Fixes missing decoupling on buck_vin)
c_vin_dec = C_0805(value="10uF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd
# Feedback
rfb = R_0805(value="100k")
rfb_div = R_0805(value="47k")
u_buck[4] += rfb[1]
rfb[2] += rfb_div[1]
rfb_div[2] += gnd
# Output Filter
l_out = L_0805(value="4.7uH")
u_buck[2] += l_out[1]
l_out[2] += vdd_3v3
c_out = C_0805(value="100uF")
c_out[1] += vdd_3v3
c_out[2] += gnd
c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vdd_3v3
c_dec_buck[2] += gnd

# --- MCU (STM32F103C8T6) ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[1] += vdd_3v3 # VBAT
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3 # VDDA
mcu[8] += gnd     # VSSA
mcu[44] += gnd    # BOOT0
mcu[7] += vdd_3v3 # NRST pullup
# PWM Outputs
mcu[29] += pwm_h_a # PA8
mcu[30] += pwm_l_a # PA9
mcu[31] += pwm_h_b # PA10
mcu[32] += pwm_l_b # PA11
mcu[15] += pwm_h_c # PA5
mcu[14] += pwm_l_c # PA4
# CAN
mcu[26] += can_txd # PB13
mcu[25] += can_rxd # PB12
# Mark all other pins NC
mcu[2, 3, 4, 5, 6, 10, 11, 12, 13, 16, 17, 18, 19, 20, 21, 22, 27, 28, 33, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46] += NC
c_mcu1 = C_0805(value="100nF")
c_mcu1[1] += vdd_3v3
c_mcu1[2] += gnd

# --- CAN Transceiver ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd 
u_can[1] += can_txd
u_can[4] += can_rxd
u_can[7] += can_h
u_can[6] += can_l
u_can[5] += NC # VREF
c_can = C_0805(value="100nF")
c_can[1] += vdd_3v3
c_can[2] += gnd

# --- 3-Phase Inverter Stage ---
phases = [('A', vsw_a, pwm_h_a, pwm_l_a), 
          ('B', vsw_b, pwm_h_b, pwm_l_b), 
          ('C', vsw_c, pwm_h_c, pwm_l_c)]

for ph_name, ph_net, p_h, p_l in phases:
    # High Side
    iso_h = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    drv_h = Part("test", "UCC5390E", footprint="test:UCC5390E")
    mos_h = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    gnd_h = Net(f"GND_PH_{ph_name}_H")
    iso_h[1] += vdd_3v3
    iso_h[2] += gnd
    iso_h[7] += drv_h[5] 
    iso_h[6] += gnd_h    
    iso_h[5] += drv_h[8] 
    drv_h[1] += vdd_3v3
    drv_h[4] += gnd
    drv_h[2] += p_h
    drv_h[3] += NC
    drv_h[7] += gnd_h
    rg_h = R_0805(value="10")
    drv_h[6] += rg_h[1]
    rg_h[2] += mos_h[4]
    mos_h[3] += gnd_h
    mos_h[1] += vin
    mos_h[2] += ph_net
    # Low Side
    iso_l = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    drv_l = Part("test", "UCC5390E", footprint="test:UCC5390E")
    mos_l = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    gnd_l = Net(f"GND_PH_{ph_name}_L")
    iso_l[1] += vdd_3v3
    iso_l[2] += gnd
    iso_l[7] += drv_l[5]
    iso_l[6] += gnd_l
    iso_l[5] += drv_l[8]
    drv_l[1] += vdd_3v3
    drv_l[4] += gnd
    drv_l[2] += p_l
    drv_l[3] += NC
    drv_l[7] += gnd_l
    rg_l = R_0805(value="10")
    drv_l[6] += rg_l[1]
    rg_l[2] += mos_l[4]
    mos_l[3] += gnd_l
    mos_l[1] += ph_net
    mos_l[2] += gnd
    # Decoupling
    C_0805(value="100nF")[1] += drv_h[5]
    C_0805(value="100nF")[2] += gnd_h
    C_0805(value="100nF")[1] += drv_l[5]
    C_0805(value="100nF")[2] += gnd_l

# --- Current Sensing (Fixes Shunt and Role errors) ---
adc_pins = [mcu[10], mcu[11], mcu[12]] 
ph_nets = [vsw_a, vsw_b, vsw_c]

for i in range(3):
    u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
    # Shunt resistor between sense_plus and sense_minus
    r_shunt = R_0805(value="0.01")
    u_ina[8] += r_shunt[1] # sense_plus
    r_shunt[2] += gnd       # shunt to ground
    u_ina[1] += r_shunt[2] # sense_minus (connects to the same node as shunt bottom)
    
    u_ina[6] += vdd_3v3
    u_ina[2, 4] += gnd
    u_ina[7, 3] += gnd 
    u_ina[5] += adc_pins[i]
    C_0805(value="100nF")[1] += vdd_3v3
    C_0805(value="100nF")[2] += gnd

ERC()
