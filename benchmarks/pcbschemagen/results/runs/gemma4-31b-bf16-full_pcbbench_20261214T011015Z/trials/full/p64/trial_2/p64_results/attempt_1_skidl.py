from skidl import *

# Nets
vin = Net("VIN")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")
pwm_a_h = Net("PWM_A_H")
pwm_a_l = Net("PWM_A_L")
pwm_b_h = Net("PWM_B_H")
pwm_b_l = Net("PWM_B_L")
pwm_c_h = Net("PWM_C_H")
pwm_c_l = Net("PWM_C_L")
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")
vbus_400 = Net("VBUS_400")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Auxiliary Power Supply ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
u_buck[5] += NC
# Feedback divider for 3.3V (approximate)
rfb = R_0805(value="10k")
rb = R_0805(value="1k")
u_buck[4] += rfb[1]
rfb[2] += rb[1]
rb[2] += gnd
u_buck[2] += C_0805(value="10uF")[1] # Simplified inductor/cap
C_0805(value="10uF")[2] += gnd # Simplified
# Note: In real HW, an inductor L is required on pin 2.
l_buck = Part("test", "L", value="4.7uH", footprint="test:L_0805")
u_buck[2] += l_buck[1]
l_buck[2] += vdd_3v3
c_out = C_0805(value="100uF")
c_out[1] += vdd_3v3
c_out[2] += gnd

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47, 8] += gnd
mcu[44] += gnd # BOOT0
mcu[7] += vdd_3v3 # NRST pullup
mcu[26] += can_txd # PB13
mcu[25] += can_rxd # PB12
# PWM Outputs
mcu[29] += pwm_a_h # PA8
mcu[15] += pwm_a_l # PA5
mcu[14] += pwm_b_h # PA4
mcu[16] += pwm_b_l # PA6
mcu[17] += pwm_c_h # PA7
mcu[10] += pwm_c_l # PA0

# MCU Decoupling
c_mcu = C_0805(value="100nF")
c_mcu[1] += vdd_3v3
c_mcu[2] += gnd

# --- CAN Transceiver ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd # High speed mode
u_can[1] += can_txd
u_can[4] += can_rxd
u_can[7] += can_h
u_can[6] += can_l

# --- 3-Phase Inverter Stage ---
phases = [('A', vsw_a, pwm_a_h, pwm_a_l), 
          ('B', vsw_b, pwm_b_h, pwm_b_l), 
          ('C', vsw_c, pwm_c_h, pwm_c_l)]

for ph_name, ph_net, ph_h_pwm, ph_l_pwm in phases:
    # High Side
    iso_h = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    drv_h = Part("test", "UCC5390E", footprint="test:UCC5390E")
    q_h = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    
    gnd_h = Net(f"GND_{ph_name}_H")
    vdd_h = Net(f"VDD_{ph_name}_H")
    vee_h = Net(f"VEE_{ph_name}_H")
    
    iso_h[1] += vdd_3v3
    iso_h[2] += gnd
    iso_h[7] += vdd_h
    iso_h[6] += gnd_h
    iso_h[5] += vee_h
    
    drv_h[1] += vdd_3v3
    drv_h[4] += gnd
    drv_h[5] += vdd_h
    drv_h[7] += gnd_h
    drv_h[8] += vee_h
    drv_h[2] += ph_h_pwm
    drv_h[3] += gnd # IN- tied low
    
    rg_h = R_0805(value="10")
    drv_h[6] += rg_h[1]
    rg_h[2] += q_h[4]
    
    q_h[1] += vbus_400
    q_h[2] += ph_net
    q_h[3] += gnd_h # Kelvin Source
    drv_h[7] += q_h[3]
    
    # Low Side
    iso_l = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    drv_l = Part("test", "UCC5390E", footprint="test:UCC5390E")
    q_l = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    
    gnd_l = Net(f"GND_{ph_name}_L")
    vdd_l = Net(f"VDD_{ph_name}_L")
    vee_l = Net(f"VEE_{ph_name}_L")
    
    iso_l[1] += vdd_3v3
    iso_l[2] += gnd
    iso_l[7] += vdd_l
    iso_l[6] += gnd_l
    iso_l[5] += vee_l
    
    drv_l[1] += vdd_3v3
    drv_l[4] += gnd
    drv_l[5] += vdd_l
    drv_l[7] += gnd_l
    drv_l[8] += vee_l
    drv_l[2] += ph_l_pwm
    drv_l[3] += gnd
    
    rg_l = R_0805(value="10")
    drv_l[6] += rg_l[1]
    rg_l[2] += q_l[4]
    
    q_l[1] += ph_net
    q_l[2] += gnd
    q_l[3] += gnd_l # Kelvin Source
    drv_l[7] += q_l[3]
    
    # Decoupling for each driver
    C_0805(value="100nF")[1] += vdd_h
    C_0805(value="100nF")[2] += gnd_h
    C_0805(value="100nF")[1] += vdd_l
    C_0805(value="100nF")[2] += gnd_l

# --- Current Sensing ---
for ph_name, ph_net, _, _ in phases:
    u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
    u_ina[6] += vdd_3v3
    u_ina[2, 4] += gnd
    u_ina[7, 3] += gnd # REF pins
    u_ina[8] += ph_net # Sense +
    u_ina[1] += gnd     # Sense - (Low side sensing)
    # Output to MCU ADC
    if ph_name == 'A': u_ina[5] += mcu[11] # PA1
    if ph_name == 'B': u_ina[5] += mcu[12] # PA2
    if ph_name == 'C': u_ina[5] += mcu[13] # PA3

ERC()
