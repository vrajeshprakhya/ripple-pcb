from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")

# CAN Nets
can_txd_mcu = Net("CAN_TXD_MCU")
can_rxd_mcu = Net("CAN_RXD_MCU")
can_h = Net("CANH")
can_l = Net("CANL")

# PWM Nets
pwm = [Net(f"PWM_{i}") for i in range(6)]
# Current Sense Nets
isense_out = [Net(f"ISENSE_{i}") for i in range(3)]

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Auxiliary Power (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
u_buck[5] += NC # EN floating = enabled
u_buck[6] += C_0805(value="100nF")[1]
C_0805(value="100nF")[2] += u_buck[2] # Boot cap

# Feedback for 3.3V (Assuming Vref=0.8V: Vout = 0.8 * (1 + R1/R2))
# R1=100k, R2=33k -> approx 3.2V. Using E24: R1=100k, R2=33k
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
mcu[9] += vdd_3v3 # VDDA
mcu[8] += gnd     # VSSA
mcu[44] += gnd    # BOOT0
mcu[7] += vdd_3v3 # NRST (pull up)

# PWM Outputs (PA8, PA9, PA10, PB13, PB14, PB15 as examples)
mcu[29] += pwm[0] # PA8
mcu[30] += pwm[1] # PA9
mcu[31] += pwm[2] # PA10
mcu[26] += pwm[3] # PB13
mcu[27] += pwm[4] # PB14
mcu[28] += pwm[5] # PB15

# CAN Interface
mcu[33] += can_txd_mcu # PA12
mcu[32] += can_rxd_mcu # PA11

# --- CAN Transceiver (SN65HVD230) ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd # RS = High speed
u_can[1] += can_txd_mcu
u_can[4] += can_rxd_mcu
u_can[7] += can_h
u_can[6] += can_l

# --- Power Stage (3 Phases) ---
# Phase A: High Side (0), Low Side (1)
# Phase B: High Side (2), Low Side (3)
# Phase C: High Side (4), Low Side (5)

v_bus = Net("VBUS_400V")
v_sw = [Net(f"VSW_{c}") for c in ['A', 'B', 'C']]

for i in range(6):
    # Isolated DC/DC
    iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_pwr[1] += vdd_3v3 # Primary +VIN
    iso_pwr[2] += gnd     # Primary -VIN
    
    # Isolated Driver
    drv = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv[1] += vdd_3v3 # Primary VCC1
    drv[4] += gnd     # Primary GND1
    
    # Secondary Power
    vdd_sec = Net(f"VDD_SEC_{i}")
    gnd_sec = Net(f"GND_SEC_{i}")
    vee_sec = Net(f"VEE_SEC_{i}")
    
    iso_pwr[7] += vdd_sec
    iso_pwr[6] += gnd_sec
    iso_pwr[5] += vee_sec
    
    drv[5] += vdd_sec
    drv[7] += gnd_sec
    drv[8] += vee_sec
    
    # Decoupling for Driver
    C_0805(value="100nF")[1] += vdd_sec
    C_0805(value="100nF")[2] += gnd_sec
    
    # Logic Input
    drv[2] += pwm[i]
    drv[3] += gnd
    
    # MOSFET
    q = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    rg = R_0805(value="10")
    drv[6] += rg[1]
    rg[2] += q[4]
    
    # Kelvin Source Rule
    drv[7] += q[3]
    
    # Bridge Topology
    phase_idx = i // 2
    is_high_side = (i % 2 == 0)
    
    if is_high_side:
        q[1] += v_bus
        q[2] += v_sw[phase_idx]
    else:
        q[1] += v_sw[phase_idx]
        q[2] += gnd
        
# --- Current Sensing (INA240A1) ---
for i in range(3):
    u_sense = Part("test", "INA240A1", footprint="test:INA240A1")
    u_sense[6] += vdd_3v3
    u_sense[2, 4] += gnd
    u_sense[3, 7] += gnd # REF pins
    u_sense[5] += isense_out[i]
    
    # Connect to Low Side MOSFET Source (Approximate)
    # Low side MOSFETs are indices 1, 3, 5
    # In a real design, a shunt resistor would be here.
    # For schematic completeness:
    u_sense[8] += gnd # Shunt side 1
    u_sense[1] += gnd # Shunt side 2 (Simplified for connectivity)

# Final Decoupling for MCU
C_0805(value="100nF")[1] += vdd_3v3
C_0805(value="100nF")[2] += gnd

ERC()
