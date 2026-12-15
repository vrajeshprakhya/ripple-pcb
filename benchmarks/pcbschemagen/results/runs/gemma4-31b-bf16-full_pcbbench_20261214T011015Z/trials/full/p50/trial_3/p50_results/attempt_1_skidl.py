from skidl import *

# --- Nets ---
vin = Net("VIN")       # High Voltage Rail (400V)
vin_logic = Net("VIN_LOGIC") # Low Voltage Input for Buck (e.g. 12V)
gnd = Net("GND")       # Primary Ground
vdd_3v3 = Net("VDD_3V3")

# Phase Outputs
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
mcu[1, 2, 3, 4, 5, 6] += NC

# --- Power Supply (Buck) ---
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vin_logic
buck[1] += gnd
buck[5] += NC # EN floating
# Simple buck output setup
l_buck = Part("test", "L", value="4.7uH", footprint="test:L_0805")
c_buck = C_0805(value="100uF")
buck[2] += l_buck[1]
l_buck[2] += vdd_3v3
vdd_3v3 += c_buck[1]
c_buck[2] += gnd
buck[4] += vdd_3v3 # Simplified feedback

# MCU Decoupling
c_mcu = C_0805(value="100nF")
c_mcu[1] += vdd_3v3
c_mcu[2] += gnd

# --- Half-Bridge Implementation ---
def create_half_bridge(phase_name, pwm_high, pwm_low, adc_pin):
    # Nets for this bridge
    gnd_hs = Net(f"GND_{phase_name}_HS")
    gnd_ls = Net(f"GND_{phase_name}_LS")
    vdd_hs = Net(f"VDD_{phase_name}_HS")
    vdd_ls = Net(f"VDD_{phase_name}_LS")
    vee_hs = Net(f"VEE_{phase_name}_HS")
    vee_ls = Net(f"VEE_{phase_name}_LS")
    
    # Isolated Power
    dcdc_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    dcdc_hs[1] += vin_logic
    dcdc_hs[2] += gnd
    dcdc_hs[7] += vdd_hs
    dcdc_hs[6] += gnd_hs
    dcdc_hs[5] += vee_hs
    
    dcdc_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    dcdc_ls[1] += vin_logic
    dcdc_ls[2] += gnd
    dcdc_ls[7] += vdd_ls
    dcdc_ls[6] += gnd_ls
    dcdc_ls[5] += vee_ls
    
    # Gate Drivers
    drv_hs = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_hs[1] += vdd_3v3
    drv_hs[4] += gnd
    drv_hs[2] += pwm_high
    drv_hs[3] += gnd
    drv_hs[5] += vdd_hs
    drv_hs[7] += gnd_hs
    drv_hs[8] += vee_hs
    
    drv_ls = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_ls[1] += vdd_3v3
    drv_ls[4] += gnd
    drv_ls[2] += pwm_low
    drv_ls[3] += gnd
    drv_ls[5] += vdd_ls
    drv_ls[7] += gnd_ls
    drv_ls[8] += vee_ls
    
    # Decoupling for drivers
    c_hs = C_0805(value="100nF")
    c_hs[1] += vdd_hs; c_hs[2] += gnd_hs
    c_ls = C_0805(value="100nF")
    c_ls[1] += vdd_ls; c_ls[2] += gnd_ls
    
    # MOSFETs
    q_hs = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    
    # High Side Connections
    q_hs[1] += vin
    q_hs[2] += phase_name # Source
    q_hs[3] += gnd_hs     # Kelvin Source
    rg_hs = R_0805(value="10")
    drv_hs[6] += rg_hs[1]
    rg_hs[2] += q_hs[4]
    drv_hs[7] += q_hs[3]
    
    # Low Side Connections
    q_ls[1] += phase_name # Drain
    q_ls[2] += gnd        # Source (Power)
    q_ls[3] += gnd_ls     # Kelvin Source
    rg_ls = R_0805(value="10")
    drv_ls[6] += rg_ls[1]
    rg_ls[2] += q_ls[4]
    drv_ls[7] += q_ls[3]
    
    # Current Sense (Simplified: sensing at low side source)
    # In a real circuit, a shunt resistor would be between q_ls[2] and gnd
    shunt_net = Net(f"SHUNT_{phase_name}")
    q_ls[2] += shunt_net
    r_shunt = R_0805(value="10") # Example shunt
    r_shunt[1] += shunt_net
    r_shunt[2] += gnd
    
    ina = Part("test", "INA240A1", footprint="test:INA240A1")
    ina[6] += vdd_3v3
    ina[2, 4] += gnd
    ina[8] += shunt_net
    ina[1] += gnd
    ina[7, 3] += gnd
    ina[5] += adc_pin
    
    return phase_name

# Instantiate 3 phases
create_half_bridge(vsw_a, mcu[29], mcu[30], mcu[10]) # PA8, PA9, PA0
create_half_bridge(vsw_b, mcu[31], mcu[32], mcu[11]) # PA10, PA11, PA1
create_half_bridge(vsw_c, mcu[33], mcu[34], mcu[12]) # PA12, PA13, PA2

ERC()
