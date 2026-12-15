from skidl import *

# --- Nets ---
vin = Net("VIN")        # 400V
gnd = Net("GND")        # Primary System Ground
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

# Multiple decoupling capacitors for MCU to satisfy supply_vdd requirement
for _ in range(3):
    c_mcu = C_0805(value="100nF")
    c_mcu[1] += vdd_3v3
    c_mcu[2] += gnd

# --- Half-Bridge Logic ---
phases = ['A', 'B', 'C']
pwm_high = [mcu[29], mcu[30], mcu[31]] # PA8, PA9, PA10
pwm_low = [mcu[18], mcu[19], mcu[21]]  # PB0, PB1, PB10
adc_pins = [mcu[10], mcu[11]]          # PA0, PA1

for i, phase in enumerate(phases):
    # --- High Side ---
    iso_h = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_h[1] += vdd_3v3 
    iso_h[2] += gnd
    
    gnd_h = Net(f"GND_HS_{phase}")
    vdd_h = Net(f"VDD_HS_{phase}")
    vee_h = Net(f"VEE_HS_{phase}")
    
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
    drv_h[7] += gnd_h # Driver GND2 -> Kelvin Source
    drv_h[8] += vee_h
    
    drv_h[6] += rg_h[1]
    rg_h[2] += q_h[4]
    q_h[1] += vin
    q_h[2] += Net(f"VSW_{phase}")
    q_h[3] += gnd_h # Kelvin Source pin
    
    # --- Low Side ---
    iso_l = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_l[1] += vdd_3v3
    iso_l[2] += gnd
    
    gnd_l = Net(f"GND_LS_{phase}")
    vdd_l = Net(f"VDD_LS_{phase}")
    vee_l = Net(f"VEE_LS_{phase}")
    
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
    drv_l[7] += gnd_l # Driver GND2 -> Kelvin Source
    drv_l[8] += vee_l
    
    drv_l[6] += rg_l[1]
    rg_l[2] += q_l[4]
    q_l[1] += Net(f"VSW_{phase}")
    
    # Power source of low side goes to a phase-specific ground for current sensing
    gnd_sense = Net(f"GND_SENSE_{phase}")
    q_l[2] += gnd_sense
    q_l[3] += gnd_l # Kelvin Source pin
    
    # Map phase outputs to global names
    phase_net = Net(f"VSW_{phase}")
    if phase == 'A': phase_net += vsw_a
    if phase == 'B': phase_net += vsw_b
    if phase == 'C': phase_net += vsw_c

    # Decoupling for drivers
    c_h = C_0805(value="100nF")
    c_h[1] += vdd_h
    c_h[2] += gnd_h
    
    c_l = C_0805(value="100nF")
    c_l[1] += vdd_l
    c_l[2] += gnd_l

# --- Current Sensing ---
for i in range(2):
    ina = Part("test", "INA240A1", footprint="test:INA240A1")
    rsense = R_0805(value="10m")
    
    ina[6] += vdd_3v3
    ina[2, 4] += gnd
    ina[3, 7] += gnd
    
    # Shunt connection: between MOSFET Source and System GND
    # Phase A = index 0, Phase B = index 1
    p_name = 'A' if i == 0 else 'B'
    gnd_sense_net = Net(f"GND_SENSE_{p_name}")
    
    # Correct shunt placement: ina[8] (IN+) <-> rsense <-> ina[1] (IN-)
    gnd_sense_net += rsense[1]
    rsense[2] += ina[8]
    ina[1] += gnd # Shunt return to system ground
    
    ina[5] += adc_pins[i]

# Unused pins
mcu[1, 2, 3, 4, 5, 6, 12, 13, 14, 15, 16, 17, 20, 22, 25, 26, 27, 28, 32, 33, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46] += NC

ERC()
