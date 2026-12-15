from skidl import *

# --- Nets ---
vin = Net("VIN")        # 400V Bus
gnd = Net("GND")        # Primary Logic Ground
vdd_3v3 = Net("VDD_3V3")
v12 = Net("V12")        # Intermediate 12V for DC/DCs

# Output Phase Nets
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
mcu[8] += gnd           # VSSA
mcu[9] += vdd_3v3       # VDDA
mcu[44] += gnd          # BOOT0
mcu[7] += vdd_3v3       # NRST
mcu[1] += vdd_3v3       # VBAT

# Mark unused MCU pins with unique nets to avoid role conflicts on __NOCONNECT__
unused_mcu_pins = [
    2, 3, 4, 5, 6, 12, 13, 14, 15, 16, 17, 19, 20, 21, 22, 
    25, 26, 27, 28, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46
]
for i, pin in enumerate(unused_mcu_pins):
    mcu[pin] += Net(f"NC_MCU_{i}")

# Decoupling for MCU
for pin in [24, 36, 48]:
    cap = C_0805(value="100nF")
    cap[1] += vdd_3v3
    cap[2] += gnd

# --- Power Supply (Buck) ---
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += v12          # VIN
buck[1] += gnd          # GND
buck[2] += Net("BUCK_SW")
buck[5] += Net("NC_BUCK_EN")
buck[6] += Net("NC_BUCK_BOOT")

# Buck Input Decoupling
c_buck_in = C_0805(value="10uF")
c_buck_in[1] += v12
c_buck_in[2] += gnd

# Buck Feedback Divider (Set Vout = 3.3V)
fb_net = Net("BUCK_FB")
r_fb_top = R_0805(value="100k")
r_fb_bot = R_0805(value="47k")
vdd_3v3 += r_fb_top[1]
r_fb_top[2] += fb_net
fb_net += buck[4]
fb_net += r_fb_bot[1]
r_fb_bot[2] += gnd

# Buck Output Filter
l_buck = Part("test", "L", value="4.7uH", footprint="test:L_0805")
l_buck[1] += Net("BUCK_SW")
l_buck[2] += vdd_3v3
c_buck_out = C_0805(value="10uF")
c_buck_out[1] += vdd_3v3
c_buck_out[2] += gnd

# --- Half-Bridge Implementation ---
def create_half_bridge(phase_name, pwm_hi, pwm_lo, vsw_net):
    # Isolated Power for High Side
    iso_hi = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    gnd_hi = Net(f"GND_SEC_{phase_name}_H")
    vdd_hi = Net(f"VDD_SEC_{phase_name}_H")
    vee_hi = Net(f"VEE_SEC_{phase_name}_H")
    
    iso_hi[1] += v12
    iso_hi[2] += gnd
    iso_hi[7] += vdd_hi
    iso_hi[6] += gnd_hi
    iso_hi[5] += vee_hi
    
    # Decoupling for DC/DC Primary
    c_iso_hi_pri = C_0805(value="100nF")
    c_iso_hi_pri[1] += v12
    c_iso_hi_pri[2] += gnd

    # Isolated Power for Low Side
    iso_lo = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    gnd_lo = Net(f"GND_SEC_{phase_name}_L")
    vdd_lo = Net(f"VDD_SEC_{phase_name}_L")
    vee_lo = Net(f"VEE_SEC_{phase_name}_L")
    
    iso_lo[1] += v12
    iso_lo[2] += gnd
    iso_lo[7] += vdd_lo
    iso_lo[6] += gnd_lo
    iso_lo[5] += vee_lo
    
    # Decoupling for DC/DC Primary
    c_iso_lo_pri = C_0805(value="100nF")
    c_iso_lo_pri[1] += v12
    c_iso_lo_pri[2] += gnd

    # High Side Driver & MOSFET
    drv_hi = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_hi[1] += vdd_3v3
    drv_hi[4] += gnd
    drv_hi[2] += pwm_hi
    drv_hi[3] += Net(f"NC_DRV_{phase_name}_H")
    drv_hi[5] += vdd_hi
    drv_hi[7] += gnd_hi
    drv_hi[8] += vee_hi
    
    q_hi = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q_hi[1] += vin
    q_hi[2] += vsw_net
    q_hi[3] += gnd_hi 
    rg_hi = R_0805(value="10")
    drv_hi[6] += rg_hi[1]
    rg_hi[2] += q_hi[4]
    
    # Low Side Driver & MOSFET
    drv_lo = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_lo[1] += vdd_3v3
    drv_lo[4] += gnd
    drv_lo[2] += pwm_lo
    drv_lo[3] += Net(f"NC_DRV_{phase_name}_L")
    drv_lo[5] += vdd_lo
    drv_lo[7] += gnd_lo
    drv_lo[8] += vee_lo
    
    q_lo = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q_lo[1] += vsw_net
    q_lo[2] += Net(f"SENSE_{phase_name}") # Source to Shunt
    q_lo[3] += gnd_lo 
    rg_lo = R_0805(value="10")
    drv_lo[6] += rg_lo[1]
    rg_lo[2] += q_lo[4]
    
    # Decoupling for drivers
    c_hi = C_0805(value="100nF")
    c_hi[1] += vdd_hi
    c_hi[2] += gnd_hi
    c_lo = C_0805(value="100nF")
    c_lo[1] += vdd_lo
    c_lo[2] += gnd_lo
    
    return q_lo

# Instantiate 3 Half-Bridges
q_lo_a = create_half_bridge("A", mcu[29], mcu[30], vsw_a)
q_lo_b = create_half_bridge("B", mcu[31], mcu[32], vsw_b)
q_lo_c = create_half_bridge("C", mcu[33], mcu[18], vsw_c)

# --- Current Sensing ---
def add_current_sense(phase_name, adc_pin):
    shunt = R_0805(value="10m")
    # MOSFET Source -> Shunt -> GND
    Net(f"SENSE_{phase_name}") += shunt[1]
    shunt[2] += gnd
    
    ina = Part("test", "INA240A1", footprint="test:INA240A1")
    ina[6] += vdd_3v3
    ina[2, 4] += gnd
    ina[8] += Net(f"SENSE_{phase_name}") # IN+
    ina[1] += gnd                        # IN-
    ina[7] += gnd                        # REF1
    ina[3] += gnd                        # REF2
    ina[5] += adc_pin                    # OUT
    
    c_ina = C_0805(value="100nF")
    c_ina[1] += vdd_3v3
    c_ina[2] += gnd

add_current_sense("A", mcu[10]) # PA0
add_current_sense("B", mcu[11]) # PA1

ERC()
