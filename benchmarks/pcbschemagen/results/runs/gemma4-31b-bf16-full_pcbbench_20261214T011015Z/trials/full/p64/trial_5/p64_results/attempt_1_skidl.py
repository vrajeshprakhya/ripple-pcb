from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_3v3 = Net("VDD_3V3")

# Phase Nets
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")
vbus_400v = Net("VBUS_400V") # The 400V DC rail

# CAN Nets
can_h = Net("CANH")
can_l = Net("CANL")
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Auxiliary Supply (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC # EN floating
u_buck[6] += u_buck[2] # BOOT to SW
# Feedback loop for 3.3V: Vout = 0.8V * (1 + R1/R2) -> R1=3.1k, R2=1k approx
r_fb1 = R_0805(value="3.1k")
r_fb2 = R_0805(value="1k")
u_buck[4] += r_fb1[1]
r_fb1[2] += r_fb2[1]
r_fb2[2] += gnd_pri
u_buck[2] += C_0805(value="10uF")[1] # Simplified output filter
C_0805(value="10uF")[2] += gnd_pri # This is a placeholder for the inductor/cap filter
# Correcting buck output to vdd_3v3 (conceptual connection for the net)
vdd_3v3 += u_buck[2] # In reality, an inductor is here.

# --- MCU (STM32F103C8T6) ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24] += vdd_3v3
mcu[36] += vdd_3v3
mcu[48] += vdd_3v3
mcu[9]  += vdd_3v3
mcu[23] += gnd_pri
mcu[35] += gnd_pri
mcu[47] += gnd_pri
mcu[8]  += gnd_pri
mcu[44] += gnd_pri # BOOT0 low
mcu[7]  += vdd_3v3 # NRST high

# Decoupling for MCU
for p in [24, 36, 48, 9]:
    cap = C_0805(value="100nF")
    cap[1] += vdd_3v3
    cap[2] += gnd_pri

# --- CAN Transceiver (SN65HVD230) ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd_pri
u_can[8] += gnd_pri # High speed mode
u_can[1] += mcu[33] # PA12 (CAN_TX)
u_can[4] += mcu[32] # PA11 (CAN_RX)
u_can[7] += can_h
u_can[6] += can_l

# --- 3-Phase Inverter Logic ---
phases = ['A', 'B', 'C']
pwm_pins = [29, 30, 31, 10, 11, 12] # Example PWM pins PA8, PA9, PA10, PA0, PA1, PA2
adc_pins = [18, 19, 20] # PB0, PB1, PB2

for i, phase in enumerate(phases):
    # High Side and Low Side
    for side in ['HS', 'LS']:
        idx = i * 2 + (0 if side == 'HS' else 1)
        
        # Isolated DC/DC
        iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
        iso_pwr[1] += vdd_3v3 # Primary supply
        iso_pwr[2] += gnd_pri # Primary ground
        
        # Isolated Gate Driver
        drv = Part("test", "UCC5390E", footprint="test:UCC5390E")
        drv[1] += vdd_3v3 # VCC1
        drv[4] += gnd_pri # GND1
        drv[2] += mcu[pwm_pins[idx]] # IN+
        drv[3] += gnd_pri # IN-
        
        # Connect Driver to DC/DC
        drv[5] += iso_pwr[7] # VCC2 -> +VOUT
        drv[7] += iso_pwr[6] # GND2 -> 0V
        drv[8] += iso_pwr[5] # VEE2 -> -VOUT
        
        # MOSFET
        q = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
        
        # Gate Resistor
        rg = R_0805(value="10")
        drv[6] += rg[1]
        rg[2] += q[4]
        
        # Kelvin Source Connection
        drv[7] += q[3]
        
        # Power Connections
        if side == 'HS':
            q[1] += vbus_400v
            q[2] += Net(f"VSW_{phase}")
        else:
            q[1] += Net(f"VSW_{phase}")
            q[2] += gnd_pri
            
        # Decoupling for Driver Secondary
        c_sec = C_0805(value="100nF")
        c_sec[1] += drv[5]
        c_sec[2] += drv[7]

# --- Current Sensing (INA240A1) ---
for i, phase in enumerate(phases):
    u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
    u_ina[6] += vdd_3v3
    u_ina[2] += gnd_pri
    u_ina[4] += gnd_pri
    u_ina[3] += gnd_pri # REF2
    u_ina[7] += gnd_pri # REF1
    
    # Shunt connection (simplified: sensing between VSW and GND)
    u_ina[8] += Net(f"VSW_{phase}")
    u_ina[1] += gnd_pri
    
    # Output to MCU ADC
    u_ina[5] += mcu[adc_pins[i]]

# Final output nets mapping
vsw_a += Net("VSW_A")
vsw_b += Net("VSW_B")
vsw_c += Net("VSW_C")

ERC()
