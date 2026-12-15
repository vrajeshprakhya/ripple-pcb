from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")
pwm_high_a = Net("PWM_HA")
pwm_low_a = Net("PWM_LA")
pwm_high_b = Net("PWM_HB")
pwm_low_b = Net("PWM_LB")
pwm_high_c = Net("PWM_HC")
pwm_low_c = Net("PWM_LC")
can_tx = Net("CAN_TXD")
can_rx = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")
vbus_400v = Net("VBUS_400V")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Auxiliary Supply (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
# Decoupling for buck_vin
c_vin_dec = C_0805(value="10uF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd

u_buck[3] += vin
u_buck[1] += gnd
u_buck[5] += NC 
l_buck = L_0805(value="4.7uH")
u_buck[2] += l_buck[1]
l_buck[2] += vdd_3v3
c_out = C_0805(value="100uF")
c_out[1] += vdd_3v3
c_out[2] += gnd
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="47k")
vdd_3v3 += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += u_buck[2]

# --- MCU (STM32F103C8T6) ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3 
mcu[8] += gnd     
mcu[44] += gnd    
mcu[7] += vdd_3v3 

mcu[29] += pwm_high_a # PA8
mcu[10] += pwm_low_a  # PA0
mcu[11] += pwm_high_b # PA1
mcu[12] += pwm_low_b  # PA2
mcu[13] += pwm_high_c # PA3
mcu[14] += pwm_low_c  # PA4
mcu[33] += can_tx # PA12
mcu[32] += can_rx # PA11

curr_sense_a = Net("CURR_A")
curr_sense_b = Net("CURR_B")
curr_sense_c = Net("CURR_C")
mcu[15] += curr_sense_a # PA5
mcu[16] += curr_sense_b # PA6
mcu[17] += curr_sense_c # PA7

used_mcu_pins = {7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 23, 24, 29, 32, 33, 35, 36, 44, 47, 48}
for pin in range(1, 49):
    if pin not in used_mcu_pins:
        mcu[pin] += NC

for _ in range(3):
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_3v3
    c_dec[2] += gnd

# --- CAN Transceiver (SN65HVD230) ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd 
u_can[1] += can_tx
u_can[4] += can_rx
u_can[7] += can_h
u_can[6] += can_l
u_can[5] += NC 

# --- Power Stage (3 Phases) ---
phases = [
    {'high': pwm_high_a, 'low': pwm_low_a, 'vsw': vsw_a, 'cur': curr_sense_a},
    {'high': pwm_high_b, 'low': pwm_low_b, 'vsw': vsw_b, 'cur': curr_sense_b},
    {'high': pwm_high_c, 'low': pwm_low_c, 'vsw': vsw_c, 'cur': curr_sense_c},
]

for i, p in enumerate(phases):
    # High Side
    gnd_sec_h = Net(f"GND_SEC_H{i}")
    vdd_sec_h = Net(f"VDD_SEC_H{i}")
    vee_sec_h = Net(f"VEE_SEC_H{i}")
    
    dcdc_h = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    # Primary side decoupling
    c_pri_h = C_0805(value="100nF")
    c_pri_h[1] += vin
    c_pri_h[2] += gnd
    
    dcdc_h[1] += vin
    dcdc_h[2] += gnd
    dcdc_h[7] += vdd_sec_h
    dcdc_h[6] += gnd_sec_h
    dcdc_h[5] += vee_sec_h
    
    drv_h = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_h[1] += vdd_3v3
    drv_h[4] += gnd
    drv_h[2] += p['high']
    drv_h[3] += gnd 
    drv_h[5] += vdd_sec_h
    drv_h[7] += gnd_sec_h
    drv_h[8] += vee_sec_h
    
    q_h = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    rg_h = R_0805(value="10")
    drv_h[6] += rg_h[1]
    rg_h[2] += q_h[4]
    q_h[1] += vbus_400v
    q_h[2] += p['vsw']
    q_h[3] += gnd_sec_h 
    
    # Low Side
    gnd_sec_l = Net(f"GND_SEC_L{i}")
    vdd_sec_l = Net(f"VDD_SEC_L{i}")
    vee_sec_l = Net(f"VEE_SEC_L{i}")
    
    dcdc_l = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    # Primary side decoupling
    c_pri_l = C_0805(value="100nF")
    c_pri_l[1] += vin
    c_pri_l[2] += gnd
    
    dcdc_l[1] += vin
    dcdc_l[2] += gnd
    dcdc_l[7] += vdd_sec_l
    dcdc_l[6] += gnd_sec_l
    dcdc_l[5] += vee_sec_l
    
    drv_l = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_l[1] += vdd_3v3
    drv_l[4] += gnd
    drv_l[2] += p['low']
    drv_l[3] += gnd
    drv_l[5] += vdd_sec_l
    drv_l[7] += gnd_sec_l
    drv_l[8] += vee_sec_l
    
    q_l = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    rg_l = R_0805(value="10")
    drv_l[6] += rg_l[1]
    rg_l[2] += q_l[4]
    q_l[1] += p['vsw']
    
    # Shunt Resistor for Current Sense
    r_shunt = R_0805(value="10m")
    q_l[2] += r_shunt[1]
    r_shunt[2] += gnd
    
    q_l[3] += gnd_sec_l 
    
    # Current Sensing (Low Side)
    ina = Part("test", "INA240A1", footprint="test:INA240A1")
    ina[6] += vdd_3v3
    ina[2, 4] += gnd
    ina[8] += r_shunt[1] # Sense + (at MOSFET source)
    ina[1] += r_shunt[2] # Sense - (at GND)
    ina[3, 7] += gnd  
    ina[5] += p['cur']
    
    # Decoupling
    c_drv_h = C_0805(value="100nF")
    c_drv_h[1] += vdd_sec_h
    c_drv_h[2] += gnd_sec_h
    
    c_drv_l = C_0805(value="100nF")
    c_drv_l[1] += vdd_sec_l
    c_drv_l[2] += gnd_sec_l

ERC()
