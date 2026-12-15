from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_3v3 = Net("VDD_3V3")
gnd_pwr = Net("GND_PWR") # 400V Return

# MCU/CAN Nets
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# Phase Nets
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Auxiliary Power (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC # EN floating = enabled
# Simple buck config: L=4.7uH, C=100uF, Feedback divider for 3.3V
l_buck = Part("test", "L", value="4.7uH", footprint="test:L_0805")
l_buck[1] += u_buck[2]
l_buck[2] += vdd_3v3

c_out = C_0805(value="100uF")
c_out[1] += vdd_3v3
c_out[2] += gnd_pri

rfb = R_0805(value="10k")
rfb[1] += vdd_3v3
rfb[2] += u_buck[4]
cfb = R_0805(value="1k") # Simplified divider
cfb[1] += u_buck[4]
cfb[2] += gnd_pri

c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vin
c_dec_buck[2] += gnd_pri

# --- MCU (STM32F103C8T6) ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd_pri
mcu[9] += vdd_3v3
mcu[8] += gnd_pri
mcu[44] += gnd_pri # BOOT0 low
mcu[7] += vdd_3v3 # NRST pull-up

# CAN Connections
mcu[26] += can_txd # PB13
mcu[25] += can_rxd # PB12

# PWM Outputs (TIM1)
pwm_nets = [Net(f"PWM_{i}") for i in range(6)]
mcu[29] += pwm_nets[0] # PA8
mcu[15] += pwm_nets[1] # PA5 (Example mapping)
mcu[14] += pwm_nets[2] # PA4
mcu[12] += pwm_nets[3] # PA2
mcu[11] += pwm_nets[4] # PA1
mcu[10] += pwm_nets[5] # PA0

# ADC Inputs for Current Sense
adc_nets = [Net(f"CUR_{i}") for i in range(3)]
mcu[18] += adc_nets[0] # PB0
mcu[19] += adc_nets[1] # PB1
mcu[20] += adc_nets[2] # PB2

# --- CAN Transceiver ---
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_3v3
can_trv[2] += gnd_pri
can_trv[8] += gnd_pri # High speed
can_trv[1] += can_txd
can_trv[4] += can_rxd
can_trv[7] += can_h
can_trv[6] += can_l
c_dec_can = C_0805(value="100nF")
c_dec_can[1] += vdd_3v3
c_dec_can[2] += gnd_pri

# --- Power Stage (3 Phases) ---
phases = ['A', 'B', 'C']
vsw_nets = [vsw_a, vsw_b, vsw_c]

for i, ph in enumerate(phases):
    # High Side and Low Side for each phase
    for side in ['H', 'L']:
        idx = i * 2 + (0 if side == 'H' else 1)
        
        # Isolated Power
        iso_dc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
        iso_dc[1] += vdd_3v3 # Primary supply (assuming 3.3V compatible or separate rail)
        iso_dc[2] += gnd_pri
        
        # Isolated Rails
        vdd_sec = Net(f"VDD_SEC_{ph}_{side}")
        gnd_sec = Net(f"GND_SEC_{ph}_{side}")
        vee_sec = Net(f"VEE_SEC_{ph}_{side}")
        
        iso_dc[7] += vdd_sec
        iso_dc[6] += gnd_sec
        iso_dc[5] += vee_sec
        
        # Gate Driver
        drv = Part("test", "UCC5390E", footprint="test:UCC5390E")
        drv[1] += vdd_3v3
        drv[4] += gnd_pri
        drv[5] += vdd_sec
        drv[7] += gnd_sec
        drv[8] += vee_sec
        drv[2] += pwm_nets[idx]
        drv[3] += gnd_pri # IN- tied to GND
        
        # MOSFET
        q = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
        rg = R_0805(value="10")
        drv[6] += rg[1]
        rg[2] += q[4]
        q[3] += gnd_sec # Kelvin Source to Driver GND2
        
        # Power Routing
        if side == 'H':
            q[1] += Net("VIN_400V") # High voltage rail
            q[2] += vsw_nets[i]
        else:
            q[1] += vsw_nets[i]
            q[2] += gnd_pwr
            
        # Decoupling for driver secondary
        c_sec = C_0805(value="100nF")
        c_sec[1] += vdd_sec
        c_sec[2] += gnd_sec
        
        # Decoupling for driver primary
        c_pri = C_0805(value="100nF")
        c_pri[1] += vdd_3v3
        c_pri[2] += gnd_pri

    # Current Sensing (Low side of each phase)
    # Assuming a shunt resistor is placed between MOSFET Source and GND_PWR
    cs_amp = Part("test", "INA240A1", footprint="test:INA240A1")
    cs_amp[6] += vdd_3v3
    cs_amp[2, 4] += gnd_pri
    cs_amp[7, 3] += gnd_pri # REF pins to GND
    cs_amp[8] += vsw_nets[i] # Simplified: sense across low-side FET
    cs_amp[1] += gnd_pwr
    cs_amp[5] += adc_nets[i]
    c_dec_ina = C_0805(value="100nF")
    c_dec_ina[1] += vdd_3v3
    c_dec_ina[2] += gnd_pri

ERC()
