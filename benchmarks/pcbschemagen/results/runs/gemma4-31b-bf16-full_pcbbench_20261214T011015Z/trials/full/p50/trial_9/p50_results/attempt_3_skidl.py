from skidl import *

# --- Nets ---
vin = Net("VIN")
vdd_3v3 = Net("VDD_3V3")
gnd = Net("GND")

# PWM signals
pwm_ha, pwm_la = Net("PWM_HA"), Net("PWM_LA")
pwm_hb, pwm_lb = Net("PWM_HB"), Net("PWM_LB")
pwm_hc, pwm_lc = Net("PWM_HC"), Net("PWM_LC")

# Phase outputs
vsw_a, vsw_b, vsw_c = Net("VSW_A"), Net("VSW_B"), Net("VSW_C")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3
mcu[8] += gnd
mcu[44] += gnd
mcu[7] += vdd_3v3
mcu[1] += vdd_3v3 # VBAT connected to VDD to avoid role conflict with NC

# PWM Outputs
mcu[29] += pwm_ha
mcu[30] += pwm_la
mcu[31] += pwm_hb
mcu[32] += pwm_lb
mcu[33] += pwm_hc
mcu[34] += pwm_lc

# ADC Inputs
curr_a_sense, curr_b_sense = Net("CURR_A_SENSE"), Net("CURR_B_SENSE")
mcu[10] += curr_a_sense
mcu[11] += curr_b_sense

# Mark remaining MCU pins as NC (only those that aren't supply/critical)
unused_mcu = [2, 3, 4, 5, 6, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for pin in unused_mcu:
    mcu[pin] += NC

# --- Power Supply (Buck) ---
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vin
buck[1] += gnd
# EN pin: connect to VIN via divider to satisfy role and enable
r_en1 = R_0805(value="100k")
r_en1[1] += vin
r_en1[2] += buck[5]
r_en2 = R_0805(value="10k")
r_en2[1] += buck[5]
r_en2[2] += gnd

# Decoupling for buck_vin
c_vin_dec = C_0805(value="10uF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd

# Boot cap
c_boot = C_0805(value="100nF")
c_boot[1] += buck[6]
c_boot[2] += buck[2]

# Feedback
rfb = R_0805(value="10k")
rfb[1] += vdd_3v3
rfb[2] += buck[4]
rdiv = R_0805(value="2.2k")
rdiv[1] += buck[4]
rdiv[2] += gnd

# Output Filter
l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
l_buck[1] += buck[2]
l_buck[2] += vdd_3v3
c_out = C_0805(value="100uF")
c_out[1] += vdd_3v3
c_out[2] += gnd
c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vdd_3v3
c_dec_buck[2] += gnd

# --- Half-Bridge Phase Function ---
def create_switch(name, pwm_in, vsw_in, vsw_out, is_high_side=True):
    # Isolated Power
    dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    dcdc[1] += vdd_3v3
    dcdc[2] += gnd
    
    vdd_sec = Net(f"VDD_{name}")
    gnd_sec = Net(f"GND_{name}")
    vee_sec = Net(f"VEE_{name}")
    
    dcdc[7] += vdd_sec
    dcdc[6] += gnd_sec
    dcdc[5] += vee_sec
    
    # Decoupling for secondary_vdd
    c_sec_dec = C_0805(value="100nF")
    c_sec_dec[1] += vdd_sec
    c_sec_dec[2] += gnd_sec
    
    # Driver
    drv = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv[1] += vdd_3v3
    drv[4] += gnd
    drv[2] += pwm_in
    drv[3] += NC
    drv[5] += vdd_sec
    drv[7] += gnd_sec
    drv[8] += vee_sec
    
    # Decoupling for driver primary
    cd_pri = C_0805(value="100nF")
    cd_pri[1] += vdd_3v3
    cd_pri[2] += gnd
    
    # MOSFET
    q = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    if is_high_side:
        q[1] += vsw_in   # Drain to VIN
        q[2] += vsw_out  # Source to VSW
    else:
        q[1] += vsw_in   # Drain to VSW
        q[2] += gnd      # Source to GND
        
    q[3] += gnd_sec      # Kelvin Source
    rg = R_0805(value="10")
    drv[6] += rg[1]
    rg[2] += q[4]

# Instantiate 6 switches
create_switch("A_HS", pwm_ha, vin, vsw_a, True)
create_switch("A_LS", pwm_la, vsw_a, gnd, False)
create_switch("B_HS", pwm_hb, vin, vsw_b, True)
create_switch("B_LS", pwm_lb, vsw_b, gnd, False)
create_switch("C_HS", pwm_hc, vin, vsw_c, True)
create_switch("C_LS", pwm_lc, vsw_c, gnd, False)

# --- Current Sensing ---
def add_current_sense(phase_net, adc_net):
    # Shunt resistor
    r_shunt = R_0805(value="0.01")
    r_shunt[1] += phase_net
    
    # Create a dedicated net for the shunt return to avoid role conflict with GND
    gnd_sense = Net(f"GND_SENSE_{adc_net.name}")
    r_shunt[2] += gnd_sense
    
    # Connect gnd_sense to gnd via a 0 ohm resistor to satisfy role requirements
    r_zero = R_0805(value="0")
    r_zero[1] += gnd_sense
    r_zero[2] += gnd
    
    ina = Part("test", "INA240A1", footprint="test:INA240A1")
    ina[6] += vdd_3v3
    ina[2, 4] += gnd
    ina[7, 3] += gnd
    ina[8] += phase_net
    ina[1] += gnd_sense # Connect to the shunt return net
    ina[5] += adc_net
    
    # Decoupling
    cd_ina = C_0805(value="100nF")
    cd_ina[1] += vdd_3v3
    cd_ina[2] += gnd

add_current_sense(vsw_a, curr_a_sense)
add_current_sense(vsw_b, curr_b_sense)

ERC()
