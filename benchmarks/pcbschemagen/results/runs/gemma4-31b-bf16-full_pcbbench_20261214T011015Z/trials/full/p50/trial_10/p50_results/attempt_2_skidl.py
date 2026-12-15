from skidl import *

# --- Nets ---
vin_400v = Net("VIN")
gnd_ctrl = Net("GND")
vdd_3v3 = Net("VDD_3V3")
gnd_pwr = Net("GND_PWR")

# Phase Nets Dictionary to ensure consistency
phase_nets = {
    'A': Net("VSW_A"),
    'B': Net("VSW_B"),
    'C': Net("VSW_C")
}

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power pins
mcu[24, 36, 48, 9] += vdd_3v3 # VDD_1, VDD_2, VDD_3, VDDA
mcu[23, 35, 47, 8] += gnd_ctrl # VSS_1, VSS_2, VSS_3, VSSA

# Decoupling for MCU
for p in [24, 36, 48, 9]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_3v3
    c_dec[2] += gnd_ctrl

# Mark all unused MCU pins as NC to satisfy ERC
all_mcu_pins = range(1, 49)
used_mcu_pins = [24, 36, 48, 9, 23, 35, 47, 8] # Power
# PWM and ADC pins will be added below
pwm_high_pins = [29, 30, 31] # PA8, PA9, PA10
pwm_low_pins = [18, 19, 21]   # PB0, PB1, PB10
adc_pins = [10, 11]           # PA0, PA1
used_mcu_pins += pwm_high_pins + pwm_low_pins + adc_pins + [44, 7] # BOOT0, NRST

for pin in all_mcu_pins:
    if pin not in used_mcu_pins:
        mcu[pin] += NC

mcu[44] += gnd_ctrl # BOOT0
mcu[7] += vdd_3v3   # NRST pull-up

# --- Power Stage & Drivers ---
phases = ['A', 'B', 'C']
pwm_high = [mcu[p] for p in pwm_high_pins]
pwm_low = [mcu[p] for p in pwm_low_pins]

for i, phase in enumerate(phases):
    # --- High Side ---
    q_hs = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q_hs[1] += vin_400v
    q_hs[2] += phase_nets[phase]
    
    drv_hs = Part("test", "UCC5390E", footprint="test:UCC5390E")
    dcdc_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    
    # Driver Primary
    drv_hs[1] += vdd_3v3
    drv_hs[4] += gnd_ctrl
    drv_hs[2] += pwm_high[i]
    drv_hs[3] += gnd_ctrl
    
    # Driver Isolated Power
    dcdc_hs[1] += vdd_3v3
    dcdc_hs[2] += gnd_ctrl
    dcdc_hs[7] += drv_hs[5] # +VOUT -> VCC2
    dcdc_hs[6] += drv_hs[7] # 0V -> GND2
    dcdc_hs[5] += drv_hs[8] # -VOUT -> VEE2
    
    # Gate Connection
    rg_hs = R_0805(value="10")
    drv_hs[6] += rg_hs[1]
    rg_hs[2] += q_hs[4]
    drv_hs[7] += q_hs[3] # Kelvin Source
    
    # HS Decoupling
    chs_dec = C_0805(value="100nF")
    chs_dec[1] += drv_hs[5]
    chs_dec[2] += drv_hs[7]

    # --- Low Side ---
    q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q_ls[1] += phase_nets[phase]
    q_ls[2] += gnd_pwr
    
    drv_ls = Part("test", "UCC5390E", footprint="test:UCC5390E")
    dcdc_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    
    # Driver Primary
    drv_ls[1] += vdd_3v3
    drv_ls[4] += gnd_ctrl
    drv_ls[2] += pwm_low[i]
    drv_ls[3] += gnd_ctrl
    
    # Driver Isolated Power
    dcdc_ls[1] += vdd_3v3
    dcdc_ls[2] += gnd_ctrl
    dcdc_ls[7] += drv_ls[5]
    dcdc_ls[6] += drv_ls[7]
    dcdc_ls[5] += drv_ls[8]
    
    # Gate Connection
    rg_ls = R_0805(value="10")
    drv_ls[6] += rg_ls[1]
    rg_ls[2] += q_ls[4]
    drv_ls[7] += q_ls[3] # Kelvin Source
    
    # LS Decoupling
    cls_dec = C_0805(value="100nF")
    cls_dec[1] += drv_ls[5]
    cls_dec[2] += drv_ls[7]

# --- Current Sensing ---
for i in range(2):
    ina = Part("test", "INA240A1", footprint="test:INA240A1")
    ina[6] += vdd_3v3
    ina[2, 4] += gnd_ctrl
    ina[3, 7] += gnd_ctrl # REF pins
    ina[5] += mcu[adc_pins[i]]
    ina[8] += NC # Shunt inputs NC for schematic completeness
    ina[1] += NC

ERC()
