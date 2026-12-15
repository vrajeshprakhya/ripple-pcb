from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")

can_txd_mcu = Net("CAN_TXD_MCU")
can_rxd_mcu = Net("CAN_RXD_MCU")
can_h = Net("CANH")
can_l = Net("CANL")

pwm = [Net(f"PWM_{i}") for i in range(6)]
isense_out = [Net(f"ISENSE_{i}") for i in range(3)]
v_bus = Net("VBUS_400V")
v_sw = [Net(f"VSW_{c}") for c in ['A', 'B', 'C']]

# Unique NC nets to avoid role conflicts
nc_en = Net("NC_EN")
nc_mcu = Net("NC_MCU")
nc_vref = Net("NC_VREF")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Auxiliary Power (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
u_buck[5] += nc_en 

# Decoupling for buck_vin
c_vin_dec = C_0805(value="10uF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd

c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += u_buck[2]

rfb1 = R_0805(value="100k")
rfb2 = R_0805(value="33k")
vdd_3v3 += rfb1[1]
rfb1[2] += u_buck[4]
u_buck[4] += rfb2[1]
rfb2[2] += gnd

# --- MCU (STM32F103C8T6) ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3 
mcu[8] += gnd     
mcu[44] += gnd    
mcu[7] += vdd_3v3 

# PWM Outputs
mcu[29] += pwm[0] # PA8
mcu[30] += pwm[1] # PA9
mcu[31] += pwm[2] # PA10
mcu[26] += pwm[3] # PB13
mcu[27] += pwm[4] # PB14
mcu[28] += pwm[5] # PB15

# CAN Interface
mcu[33] += can_txd_mcu # PA12
mcu[32] += can_rxd_mcu # PA11

# Mark all other MCU pins NC
unused_mcu = [1, 2, 3, 4, 5, 6, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for pin in unused_mcu:
    mcu[pin] += nc_mcu

# --- CAN Transceiver (SN65HVD230) ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd 
u_can[1] += can_txd_mcu
u_can[4] += can_rxd_mcu
u_can[7] += can_h
u_can[6] += can_l
u_can[5] += nc_vref

# --- Power Stage (3 Phases) ---
for i in range(6):
    iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_pwr[1] += vdd_3v3 
    iso_pwr[2] += gnd     
    
    drv = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv[1] += vdd_3v3 
    drv[4] += gnd     
    
    vdd_sec = Net(f"VDD_SEC_{i}")
    gnd_sec = Net(f"GND_SEC_{i}")
    vee_sec = Net(f"VEE_SEC_{i}")
    
    iso_pwr[7] += vdd_sec
    iso_pwr[6] += gnd_sec
    iso_pwr[5] += vee_sec
    
    drv[5] += vdd_sec
    drv[7] += gnd_sec
    drv[8] += vee_sec
    
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_sec
    c_dec[2] += gnd_sec
    
    drv[2] += pwm[i]
    drv[3] += gnd
    
    q = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    rg = R_0805(value="10")
    drv[6] += rg[1]
    rg[2] += q[4]
    
    drv[7] += q[3] # Kelvin Source Rule
    
    phase_idx = i // 2
    if i % 2 == 0: # High Side
        q[1] += v_bus
        q[2] += v_sw[phase_idx]
    else: # Low Side
        q[1] += v_sw[phase_idx]
        q[2] += Net(f"SENSE_IN_{phase_idx}") # Connect to shunt

# --- Current Sensing (INA240A1) ---
for i in range(3):
    u_sense = Part("test", "INA240A1", footprint="test:INA240A1")
    u_sense[6] += vdd_3v3
    u_sense[2, 4] += gnd
    u_sense[3, 7] += gnd 
    u_sense[5] += isense_out[i]
    
    # Shunt Resistor (10mOhm)
    r_shunt = R_0805(value="10m")
    r_shunt[1] += Net(f"SENSE_IN_{i}")
    r_shunt[2] += gnd
    
    # Connect INA240 to shunt
    u_sense[8] += Net(f"SENSE_IN_{i}") # sense_plus
    u_sense[1] += gnd                  # sense_minus

# Final Decoupling for MCU (Need at least 2)
c_mcu1 = C_0805(value="100nF")
c_mcu1[1] += vdd_3v3
c_mcu1[2] += gnd

c_mcu2 = C_0805(value="100nF")
c_mcu2[1] += vdd_3v3
c_mcu2[2] += gnd

ERC()
