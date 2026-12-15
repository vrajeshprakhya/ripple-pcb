from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")
can_txd_in = Net("CAN_TXD")
can_rxd_in = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# Output Phase Nets
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")
vbus_400 = Net("VBUS_400")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Auxiliary Power (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
u_buck[5] += vin # Tie EN to VIN to enable and avoid NC role conflict
# Decoupling on buck_vin
c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd

# Bootstrap capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += u_buck[2] 

# Inductor and Output
l_buck = L_0805(value="4.7uH")
u_buck[2] += l_buck[1]
l_buck[2] += vdd_3v3
c_out = C_0805(value="10uF")
c_out[1] += vdd_3v3
c_out[2] += gnd

# Feedback divider
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="47k")
vdd_3v3 += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd
c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vdd_3v3
c_dec_buck[2] += gnd

# --- MCU (STM32F103C8T6) ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3
mcu[8] += gnd
mcu[44] += gnd
mcu[7] += vdd_3v3 

# Mark unused pins as NC individually to avoid shared NC net role conflicts
unused_mcu = [1, 2, 3, 4, 5, 6, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 27, 28, 32, 33, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for pin in unused_mcu:
    mcu[pin] += NC

# --- CAN Transceiver (SN65HVD230) ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd
u_can[5] += NC 
u_can[1] += mcu[26] # PB13 (CAN_TX)
u_can[4] += mcu[25] # PB12 (CAN_RX)
can_txd_in += u_can[1] 
can_rxd_in += u_can[4]
u_can[7] += can_h
u_can[6] += can_l
c_dec_can = C_0805(value="100nF")
c_dec_can[1] += vdd_3v3
c_dec_can[2] += gnd

# --- Inverter Phase Logic ---
phases = ['A', 'B', 'C']
pwm_pins = [29, 30, 31, 10, 11, 12] 
vsw_nets = [vsw_a, vsw_b, vsw_c]

for i in range(3):
    for side in ['HS', 'LS']:
        idx = i * 2 + (0 if side == 'HS' else 1)
        
        iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
        iso_pwr[1] += vdd_3v3
        iso_pwr[2] += gnd
        
        drv = Part("test", "UCC5390E", footprint="test:UCC5390E")
        drv[1] += vdd_3v3
        drv[4] += gnd
        
        gnd_sec = Net(f"GND_SEC_{phases[i]}_{side}")
        vdd_sec = Net(f"VDD_SEC_{phases[i]}_{side}")
        vee_sec = Net(f"VEE_SEC_{phases[i]}_{side}")
        
        iso_pwr[7] += vdd_sec
        iso_pwr[6] += gnd_sec
        iso_pwr[5] += vee_sec
        
        drv[5] += vdd_sec
        drv[7] += gnd_sec
        drv[8] += vee_sec
        
        drv[2] += mcu[pwm_pins[idx]]
        drv[3] += gnd
        
        q = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
        r_gate = R_0805(value="10")
        drv[6] += r_gate[1]
        r_gate[2] += q[4]
        drv[7] += q[3] 
        
        if side == 'HS':
            q[1] += vbus_400
            q[2] += vsw_nets[i]
        else:
            q[1] += vsw_nets[i]
            q[2] += gnd
            
        c_sec = C_0805(value="100nF")
        c_sec[1] += vdd_sec
        c_sec[2] += gnd_sec

# --- Current Sensing (INA240A1) ---
for i in range(3):
    u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
    u_ina[6] += vdd_3v3
    u_ina[2, 4] += gnd
    u_ina[3, 7] += gnd
    
    # To avoid role conflict on GND (buck_gnd vs sense_minus), 
    # we use a 0 ohm resistor to create a distinct net for the sense return.
    gnd_sense = Net(f"GND_SENSE_{phases[i]}")
    r_tie = R_0805(value="0")
    r_tie[1] += gnd_sense
    r_tie[2] += gnd
    
    r_shunt = R_0805(value="0.01")
    vsw_nets[i] += r_shunt[1]
    r_shunt[2] += gnd_sense
    
    u_ina[8] += r_shunt[1]
    u_ina[1] += r_shunt[2]
    u_ina[5] += mcu[10 + i] 
    c_dec_ina = C_0805(value="100nF")
    c_dec_ina[1] += vdd_3v3
    c_dec_ina[2] += gnd

ERC()
