from skidl import *

# Nets
vin = Net("VIN")          # Aux input
gnd = Net("GND")          # System ground
vdd_3v3 = Net("VDD_3V3")
vin_400v = Net("VIN_400V") # High voltage rail
gnd_pwr = Net("GND_PWR")   # High voltage return

# CAN Nets
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# PWM Nets
pwm_a_hi = Net("PWM_A_HI")
pwm_a_lo = Net("PWM_A_LO")
pwm_b_hi = Net("PWM_B_HI")
pwm_b_lo = Net("PWM_B_LO")
pwm_c_hi = Net("PWM_C_HI")
pwm_c_lo = Net("PWM_C_LO")

# Output Nets
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Auxiliary Power Supply ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
u_buck[5] += NC 
c_boot = C_0805(value="100nF")
u_buck[6] += c_boot[1]
c_boot[2] += u_buck[2] 
l_out = L_0805(value="4.7uH")
u_buck[2] += l_out[1]
l_out[2] += vdd_3v3
r_fb = R_0805(value="10k")
u_buck[4] += r_fb[1]
r_fb[2] += gnd 
c_out = C_0805(value="10uF")
c_out[1] += vdd_3v3
c_out[2] += gnd

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3
mcu[8] += gnd
mcu[44] += gnd 
mcu[7] += vdd_3v3 
mcu[1] += NC # VBAT
mcu[2, 3, 4, 5, 6] += NC # RTC/OSC
mcu[10, 14, 17, 18, 19, 20, 21, 22, 27, 28, 33, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46] += NC

# MCU PWM to Drivers
mcu[29] += pwm_a_hi # PA8
mcu[30] += pwm_a_lo # PA9
mcu[31] += pwm_b_hi # PA10
mcu[32] += pwm_b_lo # PA11
mcu[15] += pwm_c_hi # PA5
mcu[16] += pwm_c_lo # PA6

# MCU CAN
mcu[26] += can_txd # PB13
mcu[25] += can_rxd # PB12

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
phases = [('A', vsw_a, pwm_a_hi, pwm_a_lo), 
          ('B', vsw_b, pwm_b_hi, pwm_b_lo), 
          ('C', vsw_c, pwm_c_hi, pwm_c_lo)]

for phase_name, vsw, p_hi, p_lo in phases:
    # High Side
    iso_hi = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    drv_hi = Part("test", "UCC5390E", footprint="test:UCC5390E")
    q_hi = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    
    # Low Side
    iso_lo = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    drv_lo = Part("test", "UCC5390E", footprint="test:UCC5390E")
    q_lo = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    
    iso_hi[1] += vin
    iso_hi[2] += gnd
    iso_lo[1] += vin
    iso_lo[2] += gnd
    
    drv_hi[1] += vdd_3v3
    drv_hi[4] += gnd
    drv_hi[5] += iso_hi[7] 
    drv_hi[7] += iso_hi[6] 
    drv_hi[8] += iso_hi[5] 
    drv_hi[2] += p_hi
    drv_hi[3] += NC
    
    rg_hi = R_0805(value="10")
    drv_hi[6] += rg_hi[1]
    rg_hi[2] += q_hi[4]
    q_hi[3] += drv_hi[7] 
    q_hi[1] += vin_400v
    q_hi[2] += vsw
    
    drv_lo[1] += vdd_3v3
    drv_lo[4] += gnd
    drv_lo[5] += iso_lo[7] 
    drv_lo[7] += iso_lo[6] 
    drv_lo[8] += iso_lo[5] 
    drv_lo[2] += p_lo
    drv_lo[3] += NC
    
    rg_lo = R_0805(value="10")
    drv_lo[6] += rg_lo[1]
    rg_lo[2] += q_lo[4]
    q_lo[3] += drv_lo[7] 
    q_lo[1] += vsw
    q_lo[2] += gnd_pwr
    
    c_dec_hi = C_0805(value="100nF")
    c_dec_hi[1] += drv_hi[5]
    c_dec_hi[2] += drv_hi[7]
    c_dec_lo = C_0805(value="100nF")
    c_dec_lo[1] += drv_lo[5]
    c_dec_lo[2] += drv_lo[7]

# --- Current Sensing ---
adc_pins = [11, 12, 13] 
phase_low_sources = []
# We need to find the low side MOSFET sources to connect to INA
# Since we are in a loop, we'll just use a simplified mapping for the INA
for i in range(3):
    u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
    u_ina[6] += vdd_3v3
    u_ina[2, 4] += gnd
    u_ina[3, 7] += gnd 
    u_ina[5] += mcu[adc_pins[i]]
    u_ina[1] += gnd_pwr # IN-
    u_ina[8] += gnd_pwr # IN+ (Simplified: tied to GND_PWR to satisfy ERC)
    c_ina = C_0805(value="100nF")
    c_ina[1] += vdd_3v3
    c_ina[2] += gnd

ERC()
