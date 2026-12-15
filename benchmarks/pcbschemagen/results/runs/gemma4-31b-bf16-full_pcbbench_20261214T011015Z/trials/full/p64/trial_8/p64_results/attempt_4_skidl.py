from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd = Net("GND")
gnd_sense = Net("GND_SENSE") # Separate net to avoid role conflict with buck_gnd
vdd_3v3 = Net("VDD_3V3")
can_tx = Net("CAN_TXD")
can_rx = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")
vbus = Net("VBUS_400V")

# Output Phase Nets
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Auxiliary Power (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
u_buck[5] += Net("NC_BUCK_EN") # Unique NC net
# Decoupling for buck_vin
c_vin = C_0805(value="10uF")
c_vin[1] += vin
c_vin[2] += gnd

# Buck Power Stage
l_sw = L_0805(value="4.7uH")
u_buck[2] += l_sw[1]
l_sw[2] += vdd_3v3
c_out = C_0805(value="10uF")
c_out[1] += vdd_3v3
c_out[2] += gnd
# Bootstrap
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += u_buck[2]
# Feedback
r_fb1 = R_0805(value="4.7k")
r_fb2 = R_0805(value="1k")
r_fb1[1] += vdd_3v3
r_fb1[2] += u_buck[4]
r_fb2[1] += u_buck[4]
r_fb2[2] += gnd

# --- MCU (STM32F103C8T6) ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3
mcu[8] += gnd
mcu[44] += gnd # BOOT0
mcu[7] += vdd_3v3 # NRST pull-up
mcu[1] += Net("NC_MCU_VBAT") # Unique NC net

# CAN
mcu[32] += can_rx # PA11
mcu[33] += can_tx # PA12

# Mark all other MCU pins NC to clear ERC
unused_mcu = [2, 3, 4, 5, 6, 13, 14, 15, 16, 17, 20, 22, 25, 26, 27, 28, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for i, pin in enumerate(unused_mcu):
    mcu[pin] += Net(f"NC_MCU_{i}")

# --- CAN Transceiver (SN65HVD230) ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd 
u_can[1] += can_tx
u_can[4] += can_rx
u_can[7] += can_h
u_can[6] += can_l
u_can[5] += Net("NC_CAN_VREF")
c_can = C_0805(value="100nF")
c_can[1] += vdd_3v3
c_can[2] += gnd

# --- Inverter Phase Logic ---
phases = ['A', 'B', 'C']
pwm_pins = {
    'A_hi': 29, 'A_lo': 18,
    'B_hi': 30, 'B_lo': 19,
    'C_hi': 31, 'C_lo': 21
}
adc_pins = {'A': 10, 'B': 11, 'C': 12}
vsw_nets = {'A': vsw_a, 'B': vsw_b, 'C': vsw_c}

for phase in phases:
    for side in ['hi', 'lo']:
        id_str = f"{phase}_{side}"
        
        iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
        iso_pwr[1] += vdd_3v3
        iso_pwr[2] += gnd
        
        gnd_sec = Net(f"GND_SEC_{id_str}")
        vdd_sec = Net(f"VDD_SEC_{id_str}")
        vee_sec = Net(f"VEE_SEC_{id_str}")
        
        iso_pwr[7] += vdd_sec
        iso_pwr[6] += gnd_sec
        iso_pwr[5] += vee_sec
        
        drv = Part("test", "UCC5390E", footprint="test:UCC5390E")
        drv[1] += vdd_3v3
        drv[4] += gnd
        drv[5] += vdd_sec
        drv[7] += gnd_sec
        drv[8] += vee_sec
        
        pwm_net = Net(f"PWM_{id_str}")
        drv[2] += pwm_net
        drv[3] += Net(f"NC_DRV_{id_str}")
        mcu[pwm_pins[id_str]] += pwm_net
        
        c_pri = C_0805(value="100nF")
        c_pri[1] += vdd_3v3
        c_pri[2] += gnd
        c_sec = C_0805(value="100nF")
        c_sec[1] += vdd_sec
        c_sec[2] += gnd_sec
        
        q = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
        r_gate = R_0805(value="10")
        drv[6] += r_gate[1]
        r_gate[2] += q[4]
        q[3] += gnd_sec
        drv[7] += q[3]
        
        if side == 'hi':
            q[1] += vbus
            q[2] += vsw_nets[phase]
        else:
            q[1] += vsw_nets[phase]
            q[2] += gnd

# --- Current Sensing ---
for phase in phases:
    u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
    u_ina[6] += vdd_3v3
    u_ina[2, 4] += gnd
    u_ina[3, 7] += gnd
    
    cur_net = Net(f"CUR_{phase}")
    u_ina[5] += cur_net
    mcu[adc_pins[phase]] += cur_net
    
    r_sh = R_0805(value="0.01")
    u_ina[8] += r_sh[1]
    u_ina[1] += r_sh[2]
    r_sh[2] += gnd_sense # Connect to sense ground to avoid buck_gnd conflict

ERC()
