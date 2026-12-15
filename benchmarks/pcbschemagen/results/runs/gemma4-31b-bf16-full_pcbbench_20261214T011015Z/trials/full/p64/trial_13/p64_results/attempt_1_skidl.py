from skidl import *

# Nets
vin = Net("VIN") # Aux input for TPS54302
vbus = Net("VBUS_400V") # High voltage rail
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")

# Output Nets
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")
can_h = Net("CANH")
can_l = Net("CANL")

# Input Nets
can_txd_in = Net("CAN_TXD")
can_rxd_in = Net("CAN_RXD")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Auxiliary Power Supply ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
u_buck[5] += NC # EN floating
# Feedback loop for 3.3V (Typical: Vout = 0.8 * (1 + R1/R2))
# R1=10k, R2=4.7k -> ~2.5V. For 3.3V, use R1=31k (approx 30k), R2=10k
r_fb1 = R_0805(value="30k")
r_fb2 = R_0805(value="10k")
vdd_3v3 += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd

# Decoupling for Buck
c_buck = C_0805(value="10uF")
c_buck[1] += vdd_3v3
c_buck[2] += gnd

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3 # VDDA
mcu[8] += gnd     # VSSA
mcu[44] += gnd    # BOOT0
mcu[7] += vdd_3v3 # NRST pull-up (simplified)

# MCU Decoupling
for pin in [24, 36, 48]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_3v3
    c_dec[2] += gnd

# --- CAN Transceiver ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd # High speed mode
u_can[1] += mcu[33] # PA12 (CAN_TX)
u_can[4] += mcu[32] # PA11 (CAN_RX)
u_can[7] += can_h
u_can[6] += can_l

# --- Inverter Stage (3 Phases) ---
phases = ['A', 'B', 'C']
mcu_pwm_pins = [29, 30, 31, 14, 15, 16] # Example PWM pins
mcu_adc_pins = [10, 11, 12] # Current sense inputs
vsw_nets = [vsw_a, vsw_b, vsw_c]

for i in range(3):
    # High Side and Low Side for each phase
    for side in ['H', 'L']:
        idx = i * 2 + (0 if side == 'H' else 1)
        
        # Isolated Power
        iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
        iso_pwr[1] += vdd_3v3 # Using 3.3V for primary (simplified)
        iso_pwr[2] += gnd
        
        # Isolated Driver
        drv = Part("test", "UCC5390E", footprint="test:UCC5390E")
        drv[1] += vdd_3v3
        drv[4] += gnd
        drv[2] += mcu[mcu_pwm_pins[idx]] # PWM In
        drv[3] += gnd # IN-
        
        # Secondary Power Connections
        gnd_sec = Net(f"GND_SEC_{phases[i]}_{side}")
        vdd_sec = Net(f"VDD_SEC_{phases[i]}_{side}")
        vee_sec = Net(f"VEE_SEC_{phases[i]}_{side}")
        
        iso_pwr[7] += vdd_sec
        iso_pwr[6] += gnd_sec
        iso_pwr[5] += vee_sec
        
        drv[5] += vdd_sec
        drv[7] += gnd_sec
        drv[8] += vee_sec
        
        # Decoupling for Driver Secondary
        c_sec = C_0805(value="1uF")
        c_sec[1] += vdd_sec
        c_sec[2] += gnd_sec
        
        # MOSFET
        q = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
        r_gate = R_0805(value="10")
        
        drv[6] += r_gate[1]
        r_gate[2] += q[4] # Gate
        q[3] += gnd_sec    # Kelvin Source
        
        if side == 'H':
            q[1] += vbus
            q[2] += vsw_nets[i]
            # High side driver GND2 connects to MOSFET source
            drv[7] += q[3] 
        else:
            q[1] += vsw_nets[i]
            q[2] += gnd
            # Low side driver GND2 connects to MOSFET source
            drv[7] += q[3]
            gnd_sec += gnd # Low side isolated GND is system GND

    # --- Current Sensing per Phase ---
    u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
    u_ina[6] += vdd_3v3
    u_ina[2, 4] += gnd
    u_ina[3, 7] += gnd # REF pins to GND
    u_ina[8] += vsw_nets[i] # Simplified: Sense across a shunt to GND
    u_ina[1] += gnd # Shunt other end
    u_ina[5] += mcu[mcu_adc_pins[i]]

ERC()
