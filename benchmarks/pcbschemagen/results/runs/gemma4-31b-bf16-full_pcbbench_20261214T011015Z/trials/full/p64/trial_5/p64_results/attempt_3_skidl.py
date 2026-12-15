from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_3v3 = Net("VDD_3V3")
vbus_400v = Net("VBUS_400V")

# Output Nets
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")
can_h = Net("CANH")
can_l = Net("CANL")

# Input Nets
can_txd_in = Net("CAN_TXD")
can_rxd_in = Net("CAN_RXD")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Auxiliary Supply (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC
u_buck[6] += u_buck[2] # BOOT to SW
r_fb1 = R_0805(value="3.1k")
r_fb2 = R_0805(value="1k")
u_buck[4] += r_fb1[1]
r_fb1[2] += r_fb2[1]
r_fb2[2] += gnd_pri
# Simplified: Buck output to VDD_3V3
vdd_3v3 += u_buck[2]

# --- MCU (STM32F103C8T6) ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48, 9] += vdd_3v3
mcu[23, 35, 47, 8] += gnd_pri
mcu[1] += vdd_3v3 # VBAT
mcu[44] += gnd_pri # BOOT0
mcu[7] += vdd_3v3 # NRST

# Decoupling for MCU
for p in [24, 36, 48, 9]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_3v3
    c_dec[2] += gnd_pri

# Mark all other MCU pins NC
used_mcu_pins = {24, 36, 48, 9, 23, 35, 47, 8, 1, 44, 7, 33, 32, 29, 30, 31, 10, 11, 12, 18, 19, 20}
for pin in range(1, 49):
    if pin not in used_mcu_pins:
        mcu[pin] += NC

# --- CAN Transceiver (SN65HVD230) ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd_pri
u_can[8] += gnd_pri
u_can[1] += mcu[33] # PA12 (TX)
u_can[4] += mcu[32] # PA11 (RX)
u_can[7] += can_h
u_can[6] += can_l
u_can[5] += NC # VREF

# Connect input node names to the transceiver/mcu path
can_txd_in += mcu[33]
can_rxd_in += mcu[32]

# --- 3-Phase Inverter ---
phases = [('A', vsw_a), ('B', vsw_b), ('C', vsw_c)]
pwm_pins = [29, 30, 31, 10, 11, 12] # PA8, PA9, PA10, PA0, PA1, PA2
adc_pins = [18, 19, 20] # PB0, PB1, PB2

for i, (p_name, p_net) in enumerate(phases):
    for side in ['HS', 'LS']:
        idx = i * 2 + (0 if side == 'HS' else 1)
        
        # Isolated Power
        iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
        iso_pwr[1] += vdd_3v3
        iso_pwr[2] += gnd_pri
        
        # Driver
        drv = Part("test", "UCC5390E", footprint="test:UCC5390E")
        drv[1] += vdd_3v3
        drv[4] += gnd_pri
        drv[2] += mcu[pwm_pins[idx]]
        drv[3] += gnd_pri
        
        # Driver Secondary Power
        drv[5] += iso_pwr[7] # VCC2
        drv[7] += iso_pwr[6] # GND2
        drv[8] += iso_pwr[5] # VEE2
        
        # MOSFET
        q = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
        rg = R_0805(value="10")
        drv[6] += rg[1]
        rg[2] += q[4]
        drv[7] += q[3] # Kelvin Source
        
        if side == 'HS':
            q[1] += vbus_400v
            q[2] += p_net
        else:
            q[1] += p_net
            q[2] += gnd_pri
            
        # Decoupling
        c_sec = C_0805(value="100nF")
        c_sec[1] += drv[5]
        c_sec[2] += drv[7]

# --- Current Sensing (INA240A1) ---
for i, (p_name, p_net) in enumerate(phases):
    u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
    u_ina[6] += vdd_3v3
    u_ina[2, 4] += gnd_pri
    u_ina[3, 7] += gnd_pri # REF
    u_ina[8] += p_net # Sense +
    u_ina[1] += gnd_pri # Sense -
    u_ina[5] += mcu[adc_pins[i]]

ERC()
