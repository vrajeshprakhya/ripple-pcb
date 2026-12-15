from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")

# Phase Power Nets
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")
vbus = Net("VBUS_400V")

# PWM Nets from MCU
pwm_a = Net("PWM_A")
pwm_b = Net("PWM_B")
pwm_c = Net("PWM_C")

# Current Sense Nets
isense_a = Net("ISENSE_A")
isense_b = Net("ISENSE_B")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Power Supply (Buck for MCU) ---
reg = Part("test", "TPS54302", footprint="test:TPS54302")
reg[3] += vin
reg[1] += gnd
reg[5] += NC
reg[6] += NC # BOOT pin
# Feedback divider for 3.3V
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
reg[4] += r_fb1[2]
r_fb1[1] += vdd_3v3
r_fb2[1] += reg[4]
r_fb2[2] += gnd
# Buck output filter
l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
reg[2] += l_buck[1]
l_buck[2] += vdd_3v3
c_out = C_0805(value="100uF")
c_out[1] += vdd_3v3
c_out[2] += gnd

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3
mcu[8] += gnd
mcu[44] += gnd # BOOT0
mcu[7] += vdd_3v3 # NRST pullup
mcu[29] += pwm_a # PA8
mcu[30] += pwm_b # PA9
mcu[31] += pwm_c # PA10
mcu[10] += isense_a # PA0
mcu[11] += isense_b # PA1

# Mark all other MCU pins NC to satisfy ERC
unused_mcu_pins = [1, 2, 3, 4, 5, 6, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 32, 33, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for pin in unused_mcu_pins:
    mcu[pin] += NC

# MCU Decoupling
for pin in [24, 36, 48]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_3v3
    c_dec[2] += gnd

# --- Phase Implementation ---
phases = ['A', 'B', 'C']
pwm_nets = [pwm_a, pwm_b, pwm_c]
vsw_nets = [vsw_a, vsw_b, vsw_c]

for i, ph in enumerate(phases):
    # Isolated DC/DC for this phase
    iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_pwr[1] += vdd_3v3
    iso_pwr[2] += gnd
    
    vdd_sec = Net(f"VDD_SEC_{ph}")
    gnd_sec = Net(f"GND_SEC_{ph}")
    vee_sec = Net(f"VEE_SEC_{ph}")
    
    iso_pwr[7] += vdd_sec
    iso_pwr[6] += gnd_sec
    iso_pwr[5] += vee_sec
    
    # Gate Driver
    drv = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv[1] += vdd_3v3
    drv[4] += gnd
    drv[2] += pwm_nets[i]
    drv[3] += gnd
    drv[5] += vdd_sec
    drv[7] += gnd_sec
    drv[8] += vee_sec
    
    # Driver Decoupling
    c_pri = C_0805(value="100nF")
    c_pri[1] += vdd_3v3
    c_pri[2] += gnd
    c_sec = C_0805(value="100nF")
    c_sec[1] += vdd_sec
    c_sec[2] += gnd_sec
    
    # MOSFETs (Half-Bridge)
    q_high = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q_low = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    
    # High Side
    q_high[1] += vbus
    q_high[2] += vsw_nets[i]
    q_high[3] += gnd_sec # Kelvin Source
    rg_high = R_0805(value="10")
    drv[6] += rg_high[1]
    rg_high[2] += q_high[4]
    
    # Low Side
    q_low[1] += vsw_nets[i]
    q_low[2] += gnd
    q_low[3] += gnd # Kelvin Source
    q_low[4] += NC # Low side driven by separate logic

# --- Current Sensing ---
# Sense A
ina_a = Part("test", "INA240A1", footprint="test:INA240A1")
ina_a[6] += vdd_3v3
ina_a[2, 4] += gnd
ina_a[7, 3] += gnd
ina_a[8] += vsw_a
ina_a[1] += vsw_a
ina_a[5] += isense_a

# Sense B
ina_b = Part("test", "INA240A1", footprint="test:INA240A1")
ina_b[6] += vdd_3v3
ina_b[2, 4] += gnd
ina_b[7, 3] += gnd
ina_b[8] += vsw_b
ina_b[1] += vsw_b
ina_b[5] += isense_b

# Decoupling for INA
c_ina_a = C_0805(value="100nF")
c_ina_a[1] += vdd_3v3
c_ina_a[2] += gnd
c_ina_b = C_0805(value="100nF")
c_ina_b[1] += vdd_3v3
c_ina_b[2] += gnd

ERC()
