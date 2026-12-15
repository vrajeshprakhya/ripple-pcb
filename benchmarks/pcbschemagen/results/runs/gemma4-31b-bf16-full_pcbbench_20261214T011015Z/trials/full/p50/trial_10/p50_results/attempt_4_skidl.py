from skidl import *

# --- Nets ---
vin_400v = Net("VIN")
gnd_ctrl = Net("GND")
vdd_3v3 = Net("VDD_3V3")
gnd_pwr = Net("GND_PWR")

# Phase Nets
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

# PWM and ADC pins
pwm_high_pins = [29, 30, 31] # PA8, PA9, PA10
pwm_low_pins = [18, 19, 21]   # PB0, PB1, PB10
adc_pins = [10, 11]           # PA0, PA1

# Mark truly unused pins as NC (only those without strict roles)
all_mcu_pins = range(1, 49)
used_mcu_pins = [24, 36, 48, 9, 23, 35, 47, 8, 44, 7] + pwm_high_pins + pwm_low_pins + adc_pins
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
    
    drv_hs[1] += vdd_3v3
    drv_hs[4] += gnd_ctrl
    drv_hs[2] += pwm_high[i]
    drv_hs[3] += gnd_ctrl
    
    dcdc_hs[1] += vdd_3v3
    dcdc_hs[2] += gnd_ctrl
    dcdc_hs[7] += drv_hs[5] # +VOUT -> VCC2
    dcdc_hs[6] += drv_hs[7] # 0V -> GND2
    dcdc_hs[5] += drv_hs[8] # -VOUT -> VEE2
    
    rg_hs = R_0805(value="10")
    drv_hs[6] += rg_hs[1]
    rg_hs[2] += q_hs[4]
    drv_hs[7] += q_hs[3] # Kelvin Source
    
    chs_dec = C_0805(value="100nF")
    chs_dec[1] += drv_hs[5]
    chs_dec[2] += drv_hs[7]

    # --- Low Side ---
    q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q_ls[1] += phase_nets[phase]
    
    # Current Sensing Shunt for Phase A and B
    if phase in ['A', 'B']:
        r_shunt = R_0805(value="0.01")
        q_ls[2] += r_shunt[1]
        shunt_net = r_shunt[2]
    else:
        q_ls[2] += gnd_pwr
        shunt_net = gnd_pwr

    drv_ls = Part("test", "UCC5390E", footprint="test:UCC5390E")
    dcdc_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    
    drv_ls[1] += vdd_3v3
    drv_ls[4] += gnd_ctrl
    drv_ls[2] += pwm_low[i]
    drv_ls[3] += gnd_ctrl
    
    dcdc_ls[1] += vdd_3v3
    dcdc_ls[2] += gnd_ctrl
    dcdc_ls[7] += drv_ls[5]
    dcdc_ls[6] += drv_ls[7]
    dcdc_ls[5] += drv_ls[8]
    
    rg_ls = R_0805(value="10")
    drv_ls[6] += rg_ls[1]
    rg_ls[2] += q_ls[4]
    drv_ls[7] += q_ls[3] # Kelvin Source
    
    cls_dec = C_0805(value="100nF")
    cls_dec[1] += drv_ls[5]
    cls_dec[2] += drv_ls[7]

    # Connect INA240 to the shunt if this is Phase A or B
    if phase == 'A':
        ina_a = Part("test", "INA240A1", footprint="test:INA240A1")
        ina_a[6] += vdd_3v3
        ina_a[2, 4] += gnd_ctrl
        ina_a[3, 7] += gnd_ctrl
        ina_a[5] += mcu[10] # PA0
        ina_a[8] += q_ls[2] # IN+ to MOSFET Source
        ina_a[1] += shunt_net # IN- to Shunt output
    elif phase == 'B':
        ina_b = Part("test", "INA240A1", footprint="test:INA240A1")
        ina_b[6] += vdd_3v3
        ina_b[2, 4] += gnd_ctrl
        ina_b[3, 7] += gnd_ctrl
        ina_b[5] += mcu[11] # PA1
        ina_b[8] += q_ls[2] # IN+ to MOSFET Source
        ina_b[1] += shunt_net # IN- to Shunt output

ERC()
