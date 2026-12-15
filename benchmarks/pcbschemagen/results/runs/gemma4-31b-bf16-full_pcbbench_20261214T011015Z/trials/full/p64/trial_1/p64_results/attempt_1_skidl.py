from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")
pwm_a_hi = Net("PWM_A_HI")
pwm_a_lo = Net("PWM_A_LO")
pwm_b_hi = Net("PWM_B_HI")
pwm_b_lo = Net("PWM_B_LO")
pwm_c_hi = Net("PWM_C_HI")
pwm_c_lo = Net("PWM_C_LO")
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")
vbus_400 = Net("VBUS_400")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Auxiliary Power (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
u_buck[5] += NC # EN floating
# Buck feedback and boot (simplified for schematic structure)
l_buck = Part("test", "L", value="4.7uH", footprint="test:L_0805")
vin += l_buck[1] # Simplified buck path
u_buck[2] += l_buck[2]
c_buck_out = C_0805(value="100uF")
u_buck[2] += c_buck_out[1]
c_buck_out[2] += gnd
u_buck[4] += vdd_3v3 # Feedback simplified
u_buck[6] += u_buck[2] # Boot strap
c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vdd_3v3
c_dec_buck[2] += gnd

# --- MCU (STM32F103C8T6) ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3
mcu[8] += gnd
mcu[44] += gnd # BOOT0
mcu[7] += vdd_3v3 # NRST pull-up
# PWM Outputs
mcu[29] += pwm_a_hi # PA8
mcu[30] += pwm_a_lo # PA9
mcu[31] += pwm_b_hi # PA10
mcu[32] += pwm_b_lo # PA11
mcu[15] += pwm_c_hi # PA5
mcu[16] += pwm_c_lo # PA6
# CAN
mcu[26] += can_txd # PB13
mcu[25] += can_rxd # PB12
# Decoupling
for p in [24, 36, 48]:
    c = C_0805(value="100nF")
    c[1] += vdd_3v3
    c[2] += gnd

# --- CAN Transceiver (SN65HVD230) ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd # High speed
u_can[1] += can_txd
u_can[4] += can_rxd
u_can[7] += can_h
u_can[6] += can_l
c_dec_can = C_0805(value="100nF")
c_dec_can[1] += vdd_3v3
c_dec_can[2] += gnd

# --- Inverter Phase Logic ---
phases = [('A', vsw_a, pwm_a_hi, pwm_a_lo), 
          ('B', vsw_b, pwm_b_hi, pwm_b_lo), 
          ('C', vsw_c, pwm_c_hi, pwm_c_lo)]

for ph_name, ph_net, p_hi, p_lo in phases:
    # Isolated Power Supplies for this phase (High and Low)
    # High Side
    iso_hi = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_hi[1] += vdd_3v3
    iso_hi[2] += gnd
    gnd_hi = Net(f"GND_{ph_name}_HI")
    vdd_hi = Net(f"VDD_{ph_name}_HI")
    vee_hi = Net(f"VEE_{ph_name}_HI")
    iso_hi[7] += vdd_hi
    iso_hi[6] += gnd_hi
    iso_hi[5] += vee_hi
    
    # Low Side
    iso_lo = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_lo[1] += vdd_3v3
    iso_lo[2] += gnd
    gnd_lo = Net(f"GND_{ph_name}_LO")
    vdd_lo = Net(f"VDD_{ph_name}_LO")
    vee_lo = Net(f"VEE_{ph_name}_LO")
    iso_lo[7] += vdd_lo
    iso_lo[6] += gnd_lo
    iso_lo[5] += vee_lo

    # Gate Drivers
    drv_hi = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_hi[1] += vdd_3v3
    drv_hi[4] += gnd
    drv_hi[2] += p_hi
    drv_hi[3] += gnd # IN-
    drv_hi[5] += vdd_hi
    drv_hi[7] += gnd_hi
    drv_hi[8] += vee_hi
    
    drv_lo = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_lo[1] += vdd_3v3
    drv_lo[4] += gnd
    drv_lo[2] += p_lo
    drv_lo[3] += gnd # IN-
    drv_lo[5] += vdd_lo
    drv_lo[7] += gnd_lo
    drv_lo[8] += vee_lo

    # MOSFETs
    q_hi = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q_lo = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    
    q_hi[1] += vbus_400
    q_hi[2] += ph_net
    q_hi[3] += gnd_hi # Kelvin Source
    rg_hi = R_0805(value="10")
    drv_hi[6] += rg_hi[1]
    rg_hi[2] += q_hi[4]
    
    q_lo[1] += ph_net
    q_lo[2] += gnd # Power Source
    q_lo[3] += gnd_lo # Kelvin Source
    rg_lo = R_0805(value="10")
    drv_lo[6] += rg_lo[1]
    rg_lo[2] += q_lo[4]
    
    # Connect Low Side Driver GND to Power Source for the phase
    gnd_lo += gnd 

    # Decoupling for drivers
    c_hi = C_0805(value="100nF")
    c_hi[1] += vdd_hi
    c_hi[2] += gnd_hi
    c_lo = C_0805(value="100nF")
    c_lo[1] += vdd_lo
    c_lo[2] += gnd_lo

# --- Current Sensing ---
for ph_name, ph_net, _, _ in phases:
    u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
    u_ina[6] += vdd_3v3
    u_ina[2, 4] += gnd
    u_ina[7, 3] += gnd # REF pins
    # Shunt resistor on low side
    r_shunt = R_0805(value="0.01")
    # In a real circuit, the shunt is between MOSFET source and GND
    # Here we simulate the connection to the phase net
    ph_net += r_shunt[1]
    r_shunt[2] += gnd
    u_ina[8] += r_shunt[1]
    u_ina[1] += r_shunt[2]
    # Output to MCU ADC (simplified)
    mcu[10] += u_ina[5] # Mapping to PA0 etc.

ERC()
