from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd_mcu = Net("GND_MCU")
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")
vdd_3v3 = Net("VDD_3V3")

# Switching Nodes
node_p1 = Net("NODE_P1")
node_p2 = Net("NODE_P2")
node_s1 = Net("NODE_S1")
node_s2 = Net("NODE_S2")

# PWM signals
pwm_p1_h = Net("PWM_P1_H")
pwm_p1_l = Net("PWM_P1_L")
pwm_p2_h = Net("PWM_P2_H")
pwm_p2_l = Net("PWM_P2_L")
pwm_s1_h = Net("PWM_S1_H")
pwm_s1_l = Net("PWM_S1_L")
pwm_s2_h = Net("PWM_S2_H")
pwm_s2_l = Net("PWM_S2_L")

# CAN signals
can_h = Net("CANH")
can_l = Net("CANL")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
# Power
for p in [24, 36, 48, 9]: mcu[p] += vdd_3v3
for p in [23, 35, 47, 8]: mcu[p] += gnd_mcu
mcu[44] += gnd_mcu # BOOT0
mcu[7] += vdd_3v3  # NRST

# PWM Mapping
mcu[29] += pwm_p1_h # PA8
mcu[30] += pwm_p1_l # PA9
mcu[31] += pwm_p2_h # PA10
mcu[12] += pwm_p2_l # PA2
mcu[11] += pwm_s1_h # PA1
mcu[13] += pwm_s1_l # PA3
mcu[14] += pwm_s2_h # PA4
mcu[15] += pwm_s2_l # PA5

# Current Sense Input
mcu[10] += Net("SENSE_OUT") # PA0

# Mark all other MCU pins NC
mcu_all_pins = range(1, 49)
mcu_used = {24, 36, 48, 9, 23, 35, 47, 8, 44, 7, 29, 30, 31, 12, 11, 13, 14, 15, 10}
for p in mcu_all_pins:
    if p not in mcu_used:
        mcu[p] += NC

# --- CAN Transceiver ---
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_3v3
can_trv[2] += gnd_mcu
can_trv[8] += gnd_mcu 
can_trv[1] += mcu[33] # PA12
can_trv[4] += mcu[32] # PA11
can_trv[7] += can_h
can_trv[6] += can_l
can_trv[5] += NC # VREF

# --- Current Sensing ---
ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += vdd_3v3
ina[2, 4] += gnd_mcu
ina[7, 3] += gnd_mcu 
r_shunt = R_0805(value="10m")
vin += r_shunt[1]
r_shunt[2] += ina[8] 
ina[1] += gnd_pri    
ina[5] += Net("SENSE_OUT")

# --- Power Stage ---
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
ind_p = Part("test", "Inductor_power", footprint="test:Inductor_power")

# Primary H-Bridge
q_p1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_p1[2] += vin
q_p1[3] += node_p1
q_p2[2] += node_p1
q_p2[3] += gnd_pri

q_p3[2] += vin
q_p3[3] += node_p2
q_p4[2] += node_p2
q_p4[3] += gnd_pri

# Transformer and Inductor
for p in [1,2,3]: xfmr[p] += node_p1
for p in [4,5,6]: xfmr[p] += node_p2
for p in [1,2,3,4,5,6]: ind_p[p] += node_p1
for p in [7,8,9,10,11,12]: ind_p[p] += node_p2

# Secondary H-Bridge
q_s1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_s1[2] += vout
q_s1[3] += node_s1
q_s2[2] += node_s1
q_s2[3] += gnd_sec

q_s3[2] += vout
q_s3[3] += node_s2
q_s4[2] += node_s2
q_s4[3] += gnd_sec

for p in [7,8,9]: xfmr[p] += node_s1
for p in [10,11,12]: xfmr[p] += node_s2

# --- Gate Drivers and Isolated Power ---
def create_driver_circuit(pwm_h, pwm_l, q_h, q_l, gnd_ref, pwr_vin):
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    
    iso_pwr[1] += pwr_vin
    iso_pwr[2] += gnd_mcu
    iso_pwr[7] += drv[5]  # VDD
    iso_pwr[6] += drv[9]  # GND
    iso_pwr[5] += drv[8]  # VEE
    
    drv[15] += vdd_3v3
    drv[9] += gnd_mcu
    drv[14] += vdd_3v3 
    drv[10] += pwm_h
    drv[11] += pwm_l
    
    # Gate Resistors
    rg_h = R_0805(value="10")
    rg_l = R_0805(value="10")
    drv[4] += rg_h[1]
    rg_h[2] += q_h[1]
    drv[6] += rg_l[1]
    rg_l[2] += q_l[1]
    
    drv[3] += gnd_ref 
    
    # NC Pins for UCC21710
    for p in [1, 2, 7, 12, 13, 16]:
        drv[p] += NC
    
    cd = C_0805(value="100nF")
    cd[1] += drv[5]
    cd[2] += drv[9]
    return drv

create_driver_circuit(pwm_p1_h, pwm_p1_l, q_p1, q_p2, gnd_pri, vin)
create_driver_circuit(pwm_p2_h, pwm_p2_l, q_p3, q_p4, gnd_pri, vin)
create_driver_circuit(pwm_s1_h, pwm_s1_l, q_s1, q_s2, gnd_sec, vout)
create_driver_circuit(pwm_s2_h, pwm_s2_l, q_s3, q_s4, gnd_sec, vout)

# --- Final Passives ---
c_in = C_film(value="1uF")
c_in[1] += vin
c_in[2] += gnd_pri

c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += gnd_sec

c_mcu = C_0805(value="100nF")
c_mcu[1] += vdd_3v3
c_mcu[2] += gnd_mcu

ERC()
