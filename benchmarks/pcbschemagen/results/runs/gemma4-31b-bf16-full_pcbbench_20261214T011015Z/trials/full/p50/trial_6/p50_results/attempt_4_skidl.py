from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")

# PWM signals from MCU
pwm_a_hi = Net("PWM_A_HI")
pwm_a_lo = Net("PWM_A_LO")
pwm_b_hi = Net("PWM_B_HI")
pwm_b_lo = Net("PWM_B_LO")
pwm_c_hi = Net("PWM_C_HI")
pwm_c_lo = Net("PWM_C_LO")

# Phase outputs
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- MCU Section ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48, 9] += vdd_3v3 # Added VDDA (pin 9)
mcu[23, 35, 47, 8] += gnd
mcu[44] += gnd # BOOT0 low
mcu[7] += vdd_3v3 # NRST pull-up

# PWM Assignments
mcu[29] += pwm_a_hi # PA8
mcu[10] += pwm_a_lo # PA0
mcu[30] += pwm_b_hi # PA9
mcu[11] += pwm_b_lo # PA1
mcu[31] += pwm_c_hi # PA10
mcu[12] += pwm_c_lo # PA2

# --- Power Supply (Buck) ---
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vin
buck[1] += gnd
buck[5] += NC
# Bootstrap Capacitor (Fixes ERC Pin 6)
c_boot = C_0805(value="100nF")
c_boot[1] += buck[6] # BOOT
c_boot[2] += buck[2] # SW
# Feedback loop
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="47k")
vdd_3v3 += r_fb1[1]
r_fb1[2] += buck[4]
buck[4] += r_fb2[1]
r_fb2[2] += gnd
# Inductor and Cap
l_buck = Part("test", "L", value="4.7uH", footprint="test:L_0805")
buck[2] += l_buck[1]
l_buck[2] += vdd_3v3
c_out = C_0805(value="100uF")
c_out[1] += vdd_3v3
c_out[2] += gnd
c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vdd_3v3
c_dec_buck[2] += gnd

# --- Half-Bridge Implementation ---
def create_half_bridge(phase_name, pwm_hi, pwm_lo, out_net):
    # Isolation Domain Nets
    gnd_sec = Net(f"GND_{phase_name}")
    vdd_sec = Net(f"VDD_{phase_name}")
    vee_sec = Net(f"VEE_{phase_name}")
    
    # DC/DC for isolated power
    dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    dcdc[1] += vdd_3v3 
    dcdc[2] += gnd
    dcdc[7] += vdd_sec
    dcdc[6] += gnd_sec
    dcdc[5] += vee_sec
    
    # Gate Drivers
    drv_hi = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_lo = Part("test", "UCC5390E", footprint="test:UCC5390E")
    
    # Primary side
    for drv in [drv_hi, drv_lo]:
        drv[1] += vdd_3v3
        drv[4] += gnd
        c_dec = C_0805(value="100nF")
        c_dec[1] += vdd_3v3
        c_dec[2] += gnd
        
    drv_hi[2] += pwm_hi
    drv_hi[3] += gnd
    drv_lo[2] += pwm_lo
    drv_lo[3] += gnd
    
    # Secondary side
    for drv in [drv_hi, drv_lo]:
        drv[5] += vdd_sec
        drv[7] += gnd_sec
        drv[8] += vee_sec
        
    # MOSFETs
    q_hi = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q_lo = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    
    # High side connections
    q_hi[1] += vin
    q_hi[2] += out_net
    q_hi[3] += drv_hi[7] # Kelvin Source Rule
    rg_hi = R_0805(value="10")
    drv_hi[6] += rg_hi[1]
    rg_hi[2] += q_hi[4]
    
    # Low side connections
    q_lo[1] += out_net
    q_lo[2] += gnd_sec
    q_lo[3] += drv_lo[7] # Kelvin Source Rule
    rg_lo = R_0805(value="10")
    drv_lo[6] += rg_lo[1]
    rg_lo[2] += q_lo[4]
    
    return q_lo, gnd_sec

# Instantiate 3 phases
q_lo_a, gnd_a = create_half_bridge("A", pwm_a_hi, pwm_a_lo, vsw_a)
q_lo_b, gnd_b = create_half_bridge("B", pwm_b_hi, pwm_b_lo, vsw_b)
q_lo_c, gnd_c = create_half_bridge("C", pwm_c_hi, pwm_c_lo, vsw_c)

# --- Current Sensing ---
def add_current_sense(q_lo, gnd_sec, mcu_pin):
    # Shunt resistor
    r_shunt = R_0805(value="0.01")
    shunt_net = Net("SHUNT_SENSE")
    
    q_lo[2] += shunt_net
    r_shunt[1] += shunt_net
    r_shunt[2] += gnd_sec
    
    ina = Part("test", "INA240A1", footprint="test:INA240A1")
    ina[6] += vdd_3v3
    ina[2, 4] += gnd
    ina[8] += shunt_net
    ina[1] += gnd_sec
    ina[7] += gnd
    ina[3] += gnd
    ina[5] += mcu_pin
    c_dec_ina = C_0805(value="100nF")
    c_dec_ina[1] += vdd_3v3
    c_dec_ina[2] += gnd

add_current_sense(q_lo_a, gnd_a, mcu[15]) # PA6
add_current_sense(q_lo_b, gnd_b, mcu[16]) # PA7

# Final MCU cleanup
mcu[1, 2, 3, 4, 5, 6, 13, 14, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 32, 33, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46] += NC

ERC()
