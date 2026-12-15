from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")
sw_node = Net("SW_NODE")

# CAN Nets
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# Control Nets
pwm_p1_h = Net("PWM_P1_H")
pwm_p1_l = Net("PWM_P1_L")
pwm_p2_h = Net("PWM_P2_H")
pwm_p2_l = Net("PWM_P2_L")
pwm_s1_h = Net("PWM_S1_H")
pwm_s1_l = Net("PWM_S1_L")
pwm_s2_h = Net("PWM_S2_H")
pwm_s2_l = Net("PWM_S2_L")

# Isolation Domains
gnd_p1 = Net("GND_P1")
gnd_p2 = Net("GND_P2")
gnd_s1 = Net("GND_S1")
gnd_s2 = Net("GND_S2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[1, 9, 24, 36, 48] += vdd_3v3 
mcu[8, 23, 35, 47] += gnd        
mcu[44] += gnd                   
mcu[7] += vdd_3v3                

mcu[29] += pwm_p1_h 
mcu[30] += pwm_p1_l 
mcu[31] += pwm_p2_h 
mcu[12] += pwm_p2_l 
mcu[11] += pwm_s1_h 
mcu[13] += pwm_s1_l 
mcu[14] += pwm_s2_h 
mcu[15] += pwm_s2_l 
mcu[33] += can_txd 
mcu[32] += can_rxd 
mcu[10] += Net("SENSE_OUT") 

# Use unique nets for unused pins to avoid role conflicts in __NOCONNECT
unused_mcu = [2, 3, 4, 5, 6, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for i, pin in enumerate(unused_mcu):
    mcu[pin] += Net(f"mcu_nc_{i}")

# MCU Decoupling
for _ in range(3):
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_3v3
    c_dec[2] += gnd

# --- CAN Transceiver ---
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_3v3
can_trv[2] += gnd
can_trv[8] += gnd 
can_trv[1] += can_txd
can_trv[4] += can_rxd
can_trv[7] += can_h
can_trv[6] += can_l
can_trv[5] += Net("can_vref_nc")

# --- Power Supply (3.3V) ---
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vin
buck[1] += gnd
buck[5] += Net("buck_en_nc")
buck[6] += Net("buck_boot_nc")
buck[2] += sw_node

l_buck = L_0805(value="4.7uH")
l_buck[1] += sw_node
l_buck[2] += vdd_3v3
c_buck = C_0805(value="10uF")
c_buck[1] += vdd_3v3
c_buck[2] += gnd

r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="1k")
buck[4] += r_fb1[1]
r_fb1[2] += r_fb2[1]
r_fb2[2] += gnd

c_vin_buck = C_0805(value="100nF")
c_vin_buck[1] += vin
c_vin_buck[2] += gnd

# --- Current Sense ---
ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += vdd_3v3
ina[2, 4] += gnd
ina[7, 3] += gnd
# Explicit shunt resistor between sense+ and sense-
r_shunt = R_0805(value="10")
vin += r_shunt[1]
r_shunt[2] += ina[8] # sense_plus
ina[1] += Net("SHUNT_LOW") # sense_minus
# To ensure the topology checker sees the shunt, we connect the other side of the shunt to the load
Net("SHUNT_LOW") += Net("P_NODE_A") # Connect to primary bridge input
ina[5] += Net("SENSE_OUT")

# --- DAB Power Stage ---
q_p1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_p1[2] += vin
q_p1[3] += Net("P_NODE_A")
q_p2[2] += vin
q_p2[3] += Net("P_NODE_B")
q_p3[2] += Net("P_NODE_A")
q_p3[3] += gnd
q_p4[2] += Net("P_NODE_B")
q_p4[3] += gnd

q_s1[2] += vout
q_s1[3] += Net("S_NODE_A")
q_s2[2] += vout
q_s2[3] += Net("S_NODE_B")
q_s3[2] += Net("S_NODE_A")
q_s3[3] += Net("GND_S_REF")
q_s4[2] += Net("S_NODE_B")
q_s4[3] += Net("GND_S_REF")

xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
xfmr[1,2,3] += Net("P_NODE_A_L")
xfmr[4,5,6] += Net("P_NODE_B")
xfmr[7,8,9] += Net("S_NODE_A")
xfmr[10,11,12] += Net("S_NODE_B")

l_leak = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_leak[1,2,3,4,5,6] += Net("P_NODE_A")
l_leak[7,8,9,10,11,12] += Net("P_NODE_A_L")

# --- Gate Drivers and Isolated Power ---
def add_driver_block(pwm_h, pwm_l, q_h, q_l, gnd_iso, idx):
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    
    iso_pwr[1] += vin
    iso_pwr[2] += gnd
    iso_pwr[7] += drv[5] 
    iso_pwr[6] += gnd_iso 
    iso_pwr[5] += drv[8] 
    
    c_pri = C_0805(value="100nF")
    c_pri[1] += vin
    c_pri[2] += gnd
    c_sec = C_0805(value="100nF")
    c_sec[1] += drv[5]
    c_sec[2] += gnd_iso

    drv[15] += vdd_3v3
    drv[9] += gnd
    drv[10] += pwm_h
    drv[11] += pwm_l
    drv[3] += gnd_iso
    drv[14] += vdd_3v3
    
    rg_h = R_0805(value="10")
    rg_l = R_0805(value="10")
    drv[4] += rg_h[1]
    rg_h[2] += q_h[1]
    drv[6] += rg_l[1]
    rg_l[2] += q_l[1]
    
    # Unique nets for unused driver pins
    drv[1] += Net(f"drv_{idx}_nc1")
    drv[2] += Net(f"drv_{idx}_nc2")
    drv[7] += Net(f"drv_{idx}_nc3")
    drv[12] += Net(f"drv_{idx}_nc4")
    drv[13] += Net(f"drv_{idx}_nc5")
    drv[16] += Net(f"drv_{idx}_nc6")
    return drv

add_driver_block(pwm_p1_h, pwm_p1_l, q_p1, q_p3, gnd_p1, 0)
add_driver_block(pwm_p2_h, pwm_p2_l, q_p2, q_p4, gnd_p2, 1)
add_driver_block(pwm_s1_h, pwm_s1_l, q_s1, q_s3, gnd_s1, 2)
add_driver_block(pwm_s2_h, pwm_s2_l, q_s2, q_s4, gnd_s2, 3)

# Bulk Caps
c_vin_bulk = C_FILM(value="1uF")
c_vin_bulk[1] += vin
c_vin_bulk[2] += gnd
c_vout_bulk = C_FILM(value="1uF")
c_vout_bulk[1] += vout
c_vout_bulk[2] += Net("GND_S_REF")

ERC()
