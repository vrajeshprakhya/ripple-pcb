from skidl import *

# --- Nets ---
vin = Net("VIN")
vdd_3v3 = Net("VDD_3V3")
gnd = Net("GND")
v_bus = Net("V_BUS")
gnd_pwr = Net("GND_PWR")

vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")

# Unique NC nets to avoid role conflicts in __NOCONNECT
nc_supply = Net("NC_SUPPLY")
nc_logic = Net("NC_LOGIC")
nc_buck = Net("NC_BUCK")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- MCU Section ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[8] += gnd           # VSSA
mcu[9] += vdd_3v3       # VDDA
mcu[44] += gnd          # BOOT0
mcu[7] += vdd_3v3       # NRST

# Assign unused pins to role-specific NC nets
mcu[1] += nc_supply     # VBAT (supply_vdd)
unused_mcu_logic = [2, 3, 4, 5, 6, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 32, 33, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for pin in unused_mcu_logic:
    mcu[pin] += nc_logic

# --- Power Supply (Buck) ---
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vin
buck[1] += gnd
buck[5] += nc_buck      # EN
buck[6] += nc_buck      # BOOT

# Decoupling for buck_vin
c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd

l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
c_buck = C_0805(value="100uF")
buck[2] += l_buck[1]
l_buck[2] += vdd_3v3
vdd_3v3 += c_buck[1]
c_buck[2] += gnd

r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="24.9k")
vdd_3v3 += r_fb1[1]
r_fb1[2] += buck[4]
buck[4] += r_fb2[1]
r_fb2[2] += gnd

c_mcu_dec = C_0805(value="100nF")
c_mcu_dec[1] += vdd_3v3
c_mcu_dec[2] += gnd

# --- Half-Bridge Implementation ---
def create_half_bridge(phase_name, pwm_pin, vsw_net):
    # Isolated Power
    dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    dcdc[1] += vin
    dcdc[2] += gnd
    
    # Decoupling for primary_vdd
    c_iso_dec = C_0805(value="100nF")
    c_iso_dec[1] += vin
    c_iso_dec[2] += gnd
    
    vdd_sec = Net(f"VDD_{phase_name}")
    gnd_sec = Net(f"GND_{phase_name}")
    vee_sec = Net(f"VEE_{phase_name}")
    
    dcdc[7] += vdd_sec
    dcdc[6] += gnd_sec
    dcdc[5] += vee_sec
    
    # Driver
    drv = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv[1] += vdd_3v3
    drv[4] += gnd
    drv[2] += pwm_pin
    drv[3] += gnd
    drv[5] += vdd_sec
    drv[7] += gnd_sec
    drv[8] += vee_sec
    
    # Decoupling
    cd_pri = C_0805(value="100nF")
    cd_pri[1] += vdd_3v3
    cd_pri[2] += gnd
    cd_sec = C_0805(value="1uF")
    cd_sec[1] += vdd_sec
    cd_sec[2] += gnd_sec
    
    # MOSFET
    q = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q[1] += v_bus
    q[2] += vsw_net
    q[3] += gnd_sec
    
    rg = R_0805(value="10")
    drv[6] += rg[1]
    rg[2] += q[4]
    
    drv[7] += q[3] # Kelvin Source
    
    return drv

create_half_bridge("A", mcu[29], vsw_a)
create_half_bridge("B", mcu[30], vsw_b)
create_half_bridge("C", mcu[31], vsw_c)

# --- Current Sensing ---
def create_current_sense(vsw_net, adc_pin):
    # Shunt resistor
    r_shunt = R_0805(value="10")
    r_shunt[1] += vsw_net
    r_shunt[2] += gnd_pwr
    
    # Create a specific net for the shunt low side to avoid GND role conflict
    shunt_low = Net("SHUNT_LOW")
    r_shunt[2] += shunt_low
    shunt_low += gnd_pwr
    
    amp = Part("test", "INA240A1", footprint="test:INA240A1")
    amp[6] += vdd_3v3
    amp[2, 4] += gnd
    amp[8] += r_shunt[1] 
    amp[1] += shunt_low # Connect to the shunt_low net
    amp[7] += gnd        
    amp[3] += gnd        
    amp[5] += adc_pin    
    
    ca = C_0805(value="100nF")
    ca[1] += vdd_3v3
    ca[2] += gnd
    
    return amp

create_current_sense(vsw_a, mcu[10])
create_current_sense(vsw_b, mcu[11])

gnd_pwr += gnd

ERC()
