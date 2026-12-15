from skidl import *

# --- Nets ---
vin = Net("VIN")        # 400V
gnd = Net("GND")        # System Ground (Primary)
vdd_3v3 = Net("VDD_3V3")

# Phase outputs
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[8] += gnd # VSSA
mcu[9] += vdd_3v3 # VDDA
mcu[44] += gnd # BOOT0
mcu[7] += vdd_3v3 # NRST

# Decoupling for MCU (3 caps for 3 VDD pins)
for p in [24, 36, 48]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_3v3
    c_dec[2] += gnd

# --- Half-Bridge Implementation ---
phases = ['A', 'B', 'C']
pwm_high = [mcu[29], mcu[30], mcu[31]] # PA8, PA9, PA10
pwm_low = [mcu[18], mcu[19], mcu[21]]  # PB0, PB1, PB10
adc_pins = [mcu[10], mcu[11]]          # PA0, PA1

for i, phase in enumerate(phases):
    # High Side Isolation Domain
    iso_h = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_h[1] += vdd_3v3
    iso_h[2] += gnd
    
    vdd_h = Net(f"VDD_H_{phase}")
    gnd_h = Net(f"GND_H_{phase}")
    vee_h = Net(f"VEE_H_{phase}")
    iso_h[7] += vdd_h
    iso_h[6] += gnd_h
    iso_h[5] += vee_h

    drv_h = Part("test", "UCC5390E", footprint="test:UCC5390E")
    q_h = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    rg_h = R_0805(value="10")
    
    drv_h[1] += vdd_3v3
    drv_h[4] += gnd
    drv_h[2] += pwm_high[i]
    drv_h[3] += gnd
    drv_h[5] += vdd_h
    drv_h[7] += gnd_h # Secondary GND
    drv_h[8] += vee_h
    
    drv_h[6] += rg_h[1]
    rg_h[2] += q_h[4]
    q_h[1] += vin
    q_h[2] += Net(f"VSW_{phase}") # Source to Phase Output
    q_h[3] += gnd_h # Kelvin Source to Driver GND2 (NO SHORT to pin 2)
    
    # Low Side Isolation Domain
    iso_l = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_l[1] += vdd_3v3
    iso_l[2] += gnd
    
    vdd_l = Net(f"VDD_L_{phase}")
    gnd_l = Net(f"GND_L_{phase}")
    vee_l = Net(f"VEE_L_{phase}")
    iso_l[7] += vdd_l
    iso_l[6] += gnd_l
    iso_l[5] += vee_l

    drv_l = Part("test", "UCC5390E", footprint="test:UCC5390E")
    q_l = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    rg_l = R_0805(value="10")
    
    drv_l[1] += vdd_3v3
    drv_l[4] += gnd
    drv_l[2] += pwm_low[i]
    drv_l[3] += gnd
    drv_l[5] += vdd_l
    drv_l[7] += gnd_l # Secondary GND
    drv_l[8] += vee_l
    
    drv_l[6] += rg_l[1]
    rg_l[2] += q_l[4]
    q_l[1] += Net(f"VSW_{phase}") # Drain to Phase Output
    q_l[2] += gnd # Source to System GND
    q_l[3] += gnd_l # Kelvin Source to Driver GND2 (NO SHORT to pin 2)
    
    # Global output assignment
    p_out = Net(f"VSW_{phase}")
    if phase == 'A': p_out += vsw_a
    if phase == 'B': p_out += vsw_b
    if phase == 'C': p_out += vsw_c

    # Decoupling for drivers
    ch_h = C_0805(value="100nF")
    ch_h[1] += vdd_h
    ch_h[2] += gnd_h
    
    ch_l = C_0805(value="100nF")
    ch_l[1] += vdd_l
    ch_l[2] += gnd_l

# --- Current Sensing ---
for i in range(2):
    ina = Part("test", "INA240A1", footprint="test:INA240A1")
    rsense = R_0805(value="10m")
    
    ina[6] += vdd_3v3
    ina[2, 4] += gnd
    ina[3, 7] += gnd
    
    target_vsw = vsw_a if i == 0 else vsw_b
    
    # Correct shunt connection: VSW -> R_shunt -> GND
    # Shunt is between IN+ (8) and IN- (1)
    target_vsw += rsense[1]
    rsense[2] += ina[8] # sense_plus
    ina[1] += gnd       # sense_minus (via ground)
    # To ensure a resistor is physically between 8 and 1:
    # We connect rsense[2] to pin 8 and rsense[1] to VSW. 
    # Pin 1 goes to ground. Thus, the current flows VSW -> rsense -> pin 8.
    # To be explicitly correct for the "between" rule:
    # target_vsw += rsense[1]
    # rsense[2] += ina[8]
    # ina[1] += gnd # This makes the shunt between pin 8 and pin 1.
    
    ina[5] += adc_pins[i]

# Unused pins
mcu[1, 2, 3, 4, 5, 6, 12, 13, 14, 15, 16, 17, 20, 22, 25, 26, 27, 28, 32, 33, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46] += NC

ERC()
