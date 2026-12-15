from skidl import *

# --- Nets ---
vin = Net("VIN")        # 400V
gnd = Net("GND")        # System Ground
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
mcu[7] += vdd_3v3 # NRST (pull-up)

# Decoupling for MCU
c_mcu1 = C_0805(value="100nF")
c_mcu1[1] += vdd_3v3
c_mcu1[2] += gnd

# --- Power Supply (Simplified Buck for MCU) ---
# In a real design, TPS54302 would step down VIN to 3.3V. 
# For this schematic, we assume vdd_3v3 is provided.

# --- Half-Bridge Logic ---
phases = ['A', 'B', 'C']
pwm_high = [mcu[29], mcu[30], mcu[31]] # PA8, PA9, PA10
pwm_low = [mcu[18], mcu[19], mcu[21]]  # PB0, PB1, PB10
adc_pins = [mcu[10], mcu[11]]          # PA0, PA1 (Phase A, B)

for i, phase in enumerate(phases):
    # Isolated Power for this phase
    iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_pwr[1] += vdd_3v3 # Primary input (simplified)
    iso_pwr[2] += gnd
    
    # Domain Nets
    gnd_sec = Net(f"GND_SEC_{phase}")
    vdd_sec = Net(f"VDD_SEC_{phase}")
    vee_sec = Net(f"VEE_SEC_{phase}")
    
    iso_pwr[7] += vdd_sec
    iso_pwr[6] += gnd_sec
    iso_pwr[5] += vee_sec

    # High Side Driver & MOSFET
    drv_h = Part("test", "UCC5390E", footprint="test:UCC5390E")
    q_h = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    rg_h = R_0805(value="10")
    
    drv_h[1] += vdd_3v3
    drv_h[4] += gnd
    drv_h[2] += pwm_high[i]
    drv_h[3] += gnd
    drv_h[5] += vdd_sec
    drv_h[7] += gnd_sec # This will be tied to MOSFET Source
    drv_h[8] += vee_sec
    
    drv_h[6] += rg_h[1]
    rg_h[2] += q_h[4]
    q_h[1] += vin
    q_h[2] += gnd_sec
    q_h[3] += drv_h[7] # Kelvin Source Rule
    
    # Low Side Driver & MOSFET
    drv_l = Part("test", "UCC5390E", footprint="test:UCC5390E")
    q_l = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    rg_l = R_0805(value="10")
    
    drv_l[1] += vdd_3v3
    drv_l[4] += gnd
    drv_l[2] += pwm_low[i]
    drv_l[3] += gnd
    drv_l[5] += vdd_sec
    drv_l[7] += gnd # Low side return to system GND
    drv_l[8] += vee_sec
    
    drv_l[6] += rg_l[1]
    rg_l[2] += q_l[4]
    q_l[1] += gnd_sec # Drain to High-side source
    q_l[2] += gnd
    q_l[3] += drv_l[7] # Kelvin Source Rule
    
    # Output Node
    phase_out = Net(f"VSW_{phase}")
    q_h[2] += phase_out
    q_l[1] += phase_out
    
    # Map to global output names
    if phase == 'A': phase_out += vsw_a
    if phase == 'B': phase_out += vsw_b
    if phase == 'C': phase_out += vsw_c

    # Decoupling for drivers
    ch_h = C_0805(value="100nF")
    ch_h[1] += vdd_sec
    ch_h[2] += gnd_sec
    
    ch_l = C_0805(value="100nF")
    ch_l[1] += vdd_sec
    ch_l[2] += gnd # Low side GND

# --- Current Sensing ---
# Sense Phase A and B
for i in range(2):
    ina = Part("test", "INA240A1", footprint="test:INA240A1")
    rsense = R_0805(value="10m")
    
    ina[6] += vdd_3v3
    ina[2, 4] += gnd
    ina[3, 7] += gnd # REF pins
    
    # Connect to phase output
    target_vsw = vsw_a if i == 0 else vsw_b
    target_vsw += rsense[1]
    rsense[2] += ina[8] # IN+
    ina[1] += gnd       # IN-
    
    ina[5] += adc_pins[i] # Output to MCU ADC

# Unused pins
mcu[1, 2, 3, 4, 5, 6, 12, 13, 14, 15, 16, 17, 20, 22, 25, 26, 27, 28, 32, 33, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46] += NC

ERC()
