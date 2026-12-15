from skidl import *

# --- Nets ---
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
vbus = Net("VBUS_400V")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Auxiliary Power (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
u_buck[5] += NC
# Simple buck config: L=4.7uH, C=100uF, FB divider for 3.3V
l_buck = Part("test", "L", value="4.7uH", footprint="test:L_0805")
u_buck[2] += l_buck[1]
l_buck[2] += vdd_3v3
c_out = C_0805(value="100uF")
c_out[1] += vdd_3v3
c_out[2] += gnd
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="47k")
vdd_3v3 += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd
c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vin
c_dec_buck[2] += gnd

# --- MCU (STM32F103C8T6) ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3
mcu[8] += gnd
mcu[44] += gnd
mcu[7] += vdd_3v3 # Pull-up reset
mcu[1] += NC
# PWM Outputs
mcu[29] += pwm_a_h # PA8
mcu[30] += pwm_a_l # PA9
mcu[31] += pwm_b_h # PA10
mcu[32] += pwm_b_l # PA11
mcu[33] += pwm_c_h # PA12
mcu[34] += pwm_c_l # PA13
# CAN
mcu[26] += can_txd # PB13
mcu[25] += can_rxd # PB12
# ADC Inputs for Current Sense
mcu[10] += Net("CUR_A") # PA0
mcu[11] += Net("CUR_B") # PA1
mcu[12] += Net("CUR_C") # PA2
c_dec_mcu = C_0805(value="100nF")
c_dec_mcu[1] += vdd_3v3
c_dec_mcu[2] += gnd

# --- CAN Transceiver (SN65HVD230) ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd
u_can[1] += can_txd
u_can[4] += can_rxd
u_can[7] += can_h
u_can[6] += can_l
c_dec_can = C_0805(value="100nF")
c_dec_can[1] += vdd_3v3
c_dec_can[2] += gnd

# --- Phase Inverter Logic ---
phases = ['A', 'B', 'C']
pwm_nets = {
    'A': {'H': pwm_a_h, 'L': pwm_a_l},
    'B': {'H': pwm_b_h, 'L': pwm_b_l},
    'C': {'H': pwm_c_h, 'L': pwm_c_l},
}
vsw_nets = {'A': vsw_a, 'B': vsw_b, 'C': vsw_c}

for p in phases:
    # High Side
    iso_h = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    drv_h = Part("test", "UCC5390E", footprint="test:UCC5390E")
    q_h = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    
    gnd_h = Net(f"GND_H_{p}")
    vdd_h = Net(f"VDD_H_{p}")
    vee_h = Net(f"VEE_H_{p}")
    
    iso_h[1] += vin
    iso_h[2] += gnd
    iso_h[7] += vdd_h
    iso_h[6] += gnd_h
    iso_h[5] += vee_h
    
    drv_h[1] += vdd_3v3
    drv_h[4] += gnd
    drv_h[5] += vdd_h
    drv_h[7] += gnd_h
    drv_h[8] += vee_h
    drv_h[2] += pwm_nets[p]['H']
    drv_h[3] += gnd
    
    rg_h = R_0805(value="10")
    drv_h[6] += rg_h[1]
    rg_h[2] += q_h[4]
    
    q_h[1] += vbus
    q_h[2] += vsw_nets[p]
    q_h[3] += gnd_h
    drv_h[7] += q_h[3]
    
    # Low Side
    iso_l = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    drv_l = Part("test", "UCC5390E", footprint="test:UCC5390E")
    q_l = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    
    gnd_l = Net(f"GND_L_{p}")
    vdd_l = Net(f"VDD_L_{p}")
    vee_l = Net(f"VEE_L_{p}")
    
    iso_l[1] += vin
    iso_l[2] += gnd
    iso_l[7] += vdd_l
    iso_l[6] += gnd_l
    iso_l[5] += vee_l
    
    drv_l[1] += vdd_3v3
    drv_l[4] += gnd
    drv_l[5] += vdd_l
    drv_l[7] += gnd_l
    drv_l[8] += vee_l
    drv_l[2] += pwm_nets[p]['L']
    drv_l[3] += gnd
    
    rg_l = R_0805(value="10")
    drv_l[6] += rg_l[1]
    rg_l[2] += q_l[4]
    
    q_l[1] += vsw_nets[p]
    q_l[2] += gnd
    q_l[3] += gnd_l
    drv_l[7] += q_l[3]

    # Current Sense
    ina = Part("test", "INA240A1", footprint="test:INA240A1")
    ina[6] += vdd_3v3
    ina[2, 4] += gnd
    ina[7, 3] += gnd # REF pins to GND
    ina[8] += q_l[2] # Sense + (at source)
    ina[1] += gnd     # Sense - (to GND via shunt)
    ina[5] += Net(f"CUR_{p}")
    
    # Decoupling for drivers
    C_0805(value="100nF")[1] += vdd_h
    C_0805(value="100nF")[2] += gnd_h
    C_0805(value="100nF")[1] += vdd_l
    C_0805(value="100nF")[2] += gnd_l

# Connect current sense nets to MCU
mcu[10] += Net("CUR_A")
mcu[11] += Net("CUR_B")
mcu[12] += Net("CUR_C")

ERC()
