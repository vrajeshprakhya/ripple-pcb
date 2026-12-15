from skidl import *

# --- Nets ---
vin = Net("VIN")        # Logic supply (e.g. 12V)
vdd_3v3 = Net("VDD_3V3")
gnd = Net("GND")
v_bus = Net("V_BUS")     # 400V Rail
gnd_pwr = Net("GND_PWR")

# Phase outputs
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")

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
mcu[7] += vdd_3v3       # NRST (pull-up)

# --- Power Supply (Buck) ---
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vin
buck[1] += gnd
buck[5] += NC           # EN floating
# Simple LC filter for buck
l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
c_buck = C_0805(value="100uF")
buck[2] += l_buck[1]
l_buck[2] += vdd_3v3
vdd_3v3 += c_buck[1]
c_buck[2] += gnd
# Feedback divider
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="24.9k")
vdd_3v3 += r_fb1[1]
r_fb1[2] += buck[4]
buck[4] += r_fb2[1]
r_fb2[2] += gnd

# MCU Decoupling
c_mcu_dec = C_0805(value="100nF")
c_mcu_dec[1] += vdd_3v3
c_mcu_dec[2] += gnd

# --- Half-Bridge Implementation ---
def create_half_bridge(phase_name, pwm_pin, vsw_net):
    # Isolated Power
    dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    dcdc[1] += vin
    dcdc[2] += gnd
    
    # Nets for this specific bridge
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
    
    # Decoupling for driver
    cd_pri = C_0805(value="100nF")
    cd_pri[1] += vdd_3v3
    cd_pri[2] += gnd
    cd_sec = C_0805(value="1uF")
    cd_sec[1] += vdd_sec
    cd_sec[2] += gnd_sec
    
    # MOSFET
    q = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q[1] += v_bus        # Drain
    q[2] += vsw_net      # Source
    q[3] += gnd_sec      # Kelvin Source (Rule: Driver GND2 -> KS)
    
    # Gate Resistor
    rg = R_0805(value="10")
    drv[6] += rg[1]
    rg[2] += q[4]
    
    drv[7] += q[3]       # Driver GND2 to KS
    
    return drv

# Instantiate 3 bridges
create_half_bridge("A", mcu[29], vsw_a) # PA8
create_half_bridge("B", mcu[30], vsw_b) # PA9
create_half_bridge("C", mcu[31], vsw_c) # PA10

# --- Current Sensing ---
def create_current_sense(vsw_net, adc_pin):
    # Shunt resistor
    r_shunt = R_0805(value="10")
    r_shunt[1] += vsw_net
    r_shunt[2] += gnd_pwr
    
    amp = Part("test", "INA240A1", footprint="test:INA240A1")
    amp[6] += vdd_3v3
    amp[2, 4] += gnd
    amp[8] += r_shunt[1] # IN+
    amp[1] += r_shunt[2] # IN-
    amp[7] += gnd        # REF1
    amp[3] += gnd        # REF2
    amp[5] += adc_pin    # VOUT
    
    # Decoupling
    ca = C_0805(value="100nF")
    ca[1] += vdd_3v3
    ca[2] += gnd
    
    return amp

# Sense Phase A and B
create_current_sense(vsw_a, mcu[10]) # PA0
create_current_sense(vsw_b, mcu[11]) # PA1

# Tie power ground to logic ground for current sense reference if not fully isolated
gnd_pwr += gnd

ERC()
