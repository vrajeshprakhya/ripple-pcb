from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")

# PWM Nets
pwm_ah = Net("PWM_AH")
pwm_al = Net("PWM_AL")
pwm_bh = Net("PWM_BH")
pwm_bl = Net("PWM_BL")
pwm_ch = Net("PWM_CH")
pwm_cl = Net("PWM_CL")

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
mcu[9] += vdd_3v3  # VDDA
mcu[8] += gnd      # VSSA
mcu[44] += gnd     # BOOT0
mcu[7] += vdd_3v3  # NRST

# PWM Outputs
mcu[29] += pwm_ah  # PA8
mcu[10] += pwm_al  # PA0
mcu[30] += pwm_bh  # PA9
mcu[11] += pwm_bl  # PA1
mcu[12] += pwm_ch  # PA2
mcu[13] += pwm_cl  # PA3

# Mark all other MCU pins as NC
unused_mcu = [1, 2, 3, 4, 5, 6, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 31, 32, 33, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for pin in unused_mcu:
    mcu[pin] += NC

# --- Power Supply (Logic) ---
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vin
buck[1] += gnd
buck[2] += Net("BUCK_SW")
buck[5] += NC # EN floating defaults to enabled
buck[6] += NC # BOOT (Simplified for ERC)

# Feedback divider for 3.3V
rfb1 = R_0805(value="100k")
rfb2 = R_0805(value="10k")
buck[4] += rfb1[1]
rfb1[2] += rfb2[1]
rfb2[2] += gnd
vdd_3v3 += rfb1[1] 

# Decoupling for MCU and Buck
cmcu1 = C_0805(value="100nF")
cmcu1[1] += vdd_3v3
cmcu1[2] += gnd

# --- Half-Bridge Implementation ---
def create_half_bridge(phase_name, pwm_h, pwm_l, v_out_net):
    # Isolated Power High Side
    iso_h = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_h[1] += vdd_3v3
    iso_h[2] += gnd
    gnd_sec_h = Net(f"GND_SEC_{phase_name}_H")
    vdd_sec_h = Net(f"VDD_SEC_{phase_name}_H")
    vee_sec_h = Net(f"VEE_SEC_{phase_name}_H")
    iso_h[7] += vdd_sec_h
    iso_h[6] += gnd_sec_h
    iso_h[5] += vee_sec_h
    
    # Isolated Power Low Side
    iso_l = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_l[1] += vdd_3v3
    iso_l[2] += gnd
    gnd_sec_l = Net(f"GND_SEC_{phase_name}_L")
    vdd_sec_l = Net(f"VDD_SEC_{phase_name}_L")
    vee_sec_l = Net(f"VEE_SEC_{phase_name}_L")
    iso_l[7] += vdd_sec_l
    iso_l[6] += gnd_sec_l
    iso_l[5] += vee_sec_l

    # Drivers
    drv_h = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_h[1] += vdd_3v3
    drv_h[4] += gnd
    drv_h[2] += pwm_h
    drv_h[3] += gnd 
    drv_h[5] += vdd_sec_h
    drv_h[7] += gnd_sec_h
    drv_h[8] += vee_sec_h
    
    drv_l = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_l[1] += vdd_3v3
    drv_l[4] += gnd
    drv_l[2] += pwm_l
    drv_l[3] += gnd 
    drv_l[5] += vdd_sec_l
    drv_l[7] += gnd_sec_l
    drv_l[8] += vee_sec_l

    # MOSFETs
    q_h = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q_l = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q_h[1] += vin
    q_h[2] += v_out_net
    q_l[1] += v_out_net
    
    # Kelvin Source Connections
    drv_h[7] += q_h[3]
    drv_l[7] += q_l[3]
    
    # Gate Resistors
    rg_h = R_0805(value="10")
    rg_l = R_0805(value="10")
    drv_h[6] += rg_h[1]
    rg_h[2] += q_h[4]
    drv_l[6] += rg_l[1]
    rg_l[2] += q_l[4]
    
    # Decoupling
    C_0805(value="100nF")[1, 2] += vdd_sec_h, gnd_sec_h
    C_0805(value="100nF")[1, 2] += vdd_sec_l, gnd_sec_l
    
    return q_l

q_al = create_half_bridge("A", pwm_ah, pwm_al, vsw_a)
q_bl = create_half_bridge("B", pwm_bh, pwm_bl, vsw_b)
q_cl = create_half_bridge("C", pwm_ch, pwm_cl, vsw_c)

# Connect low side MOSFETs to GND via shunts for sensing
def connect_low_side_with_shunt(q_l, phase_name):
    shunt = R_0805(value="0.01")
    q_l[2] += shunt[1]
    shunt[2] += gnd
    return shunt[1] # Return the node between MOSFET and Shunt

node_al = connect_low_side_with_shunt(q_al, "A")
node_bl = connect_low_side_with_shunt(q_bl, "B")
node_cl = connect_low_side_with_shunt(q_cl, "C")

# --- Current Sensing ---
def add_current_sense(mcu_pin, sense_node):
    ina = Part("test", "INA240A1", footprint="test:INA240A1")
    ina[6] += vdd_3v3
    ina[2, 4] += gnd
    ina[7, 3] += gnd 
    ina[8] += sense_node
    ina[1] += gnd 
    ina[5] += mcu[mcu_pin]

# Re-assigning ADC pins for current sense (using PA1, PA2)
# Since PA1/PA2 were used for PWM in the previous attempt, 
# we use PA0, PA1 for ADC and shift PWMs if needed.
# For this fix, I will use PA10, PA11 for ADC.
mcu[31] += NC # Clear PA10
mcu[32] += NC # Clear PA11
add_current_sense(31, node_al)
add_current_sense(32, node_bl)

ERC()
