from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")

can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

gnd_p_iso = Net("GND_P_ISO")
gnd_s_iso = Net("GND_S_ISO")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- Power Supply (Buck) ---
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vin
buck[1] += gnd
buck[5] += NC
buck[2] += NC # SW
buck[6] += NC # BOOT
buck[4] += vdd_3v3 
c_buck_in = C_0805(value="10uF")
c_buck_in[1] += vin
c_buck_in[2] += gnd
c_buck_out = C_0805(value="10uF")
c_buck_out[1] += vdd_3v3
c_buck_out[2] += gnd

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3
mcu[8] += gnd
mcu[44] += gnd 
mcu[7] += vdd_3v3 
mcu[1] += vdd_3v3 

mcu[33] += can_txd 
mcu[32] += can_rxd 

# Mark unused MCU pins as NC
unused_mcu = [2, 3, 4, 5, 6, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 34, 37, 38, 39, 40, 41, 43]
for p in unused_mcu:
    mcu[p] += NC

# --- CAN Transceiver ---
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_3v3
can_trv[2] += gnd
can_trv[8] += gnd 
can_trv[1] += can_txd
can_trv[4] += can_rxd
can_trv[7] += can_h
can_trv[6] += can_l
can_trv[5] += NC # VREF
c_can = C_0805(value="100nF")
c_can[1] += vdd_3v3
c_can[2] += gnd

# --- Current Sense ---
ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += vdd_3v3
ina[2, 4] += gnd
ina[7, 3] += gnd 
ina[5] += mcu[10] 
r_shunt = R_0805(value="10m")
vin_bridge = Net("VIN_BRIDGE")
vin += r_shunt[1]
r_shunt[2] += vin_bridge
ina[8] += r_shunt[1]
ina[1] += r_shunt[2]

# --- DAB Bridges ---
q_p1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_p1[2] += vin_bridge
q_p2[3] += gnd_p_iso
q_p1[3] += q_p2[2] 
q_p3[2] += q_p1[3] 
q_p4[3] += gnd_p_iso
q_p3[3] += q_p4[2] 

q_s1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_s1[2] += vout
q_s2[3] += gnd_s_iso
q_s1[3] += q_s2[2]
q_s3[2] += q_s1[3]
q_s4[3] += gnd_s_iso
q_s3[3] += q_s4[2]

xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
for p in [1, 2, 3]: xfmr[p] += q_p1[3]
for p in [4, 5, 6]: xfmr[p] += q_p3[3]
for p in [7, 8, 9]: xfmr[p] += q_s1[3]
for p in [10, 11, 12]: xfmr[p] += q_s3[3]

l_leak = Part("test", "Inductor_power", footprint="test:Inductor_power")
for p in [1, 2, 3, 4, 5, 6]: l_leak[p] += q_p1[3]
for p in [7, 8, 9, 10, 11, 12]: l_leak[p] += xfmr[1]

# --- Gate Drivers and Isolated Power ---
def add_driver_circuit(mcu_pins, q_high, q_low, gnd_iso):
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    
    iso_pwr[1] += vdd_3v3
    iso_pwr[2] += gnd
    iso_pwr[7] += drv[5] 
    iso_pwr[6] += gnd_iso 
    iso_pwr[5] += drv[8] 
    
    drv[15] += vdd_3v3
    drv[9] += gnd
    drv[3] += gnd_iso
    drv[14] += vdd_3v3 
    drv[10] += mcu_pins[0]
    drv[11] += mcu_pins[1]
    
    # Mark unused driver pins as NC
    drv[1] += NC # AIN
    drv[2] += NC # OC
    drv[7] += NC # CLMPI
    drv[12] += NC # RDY
    drv[13] += NC # FLT
    drv[16] += NC # APWM
    
    rg_h = R_0805(value="10")
    rg_l = R_0805(value="10")
    drv[4] += rg_h[1]
    rg_h[2] += q_high[1]
    drv[6] += rg_l[1]
    rg_l[2] += q_low[1]
    
    cd = C_0805(value="100nF")
    cd[1] += drv[5]
    cd[2] += gnd_iso
    return drv

add_driver_circuit([mcu[29], mcu[30]], q_p1, q_p2, gnd_p_iso)
add_driver_circuit([mcu[31], mcu[42]], q_p3, q_p4, gnd_p_iso)
add_driver_circuit([mcu[45], mcu[46]], q_s1, q_s2, gnd_s_iso)
add_driver_circuit([mcu[11], mcu[12]], q_s3, q_s4, gnd_s_iso)

c_in = C_film(value="1uF")
c_in[1] += vin
c_in[2] += gnd
c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += gnd_s_iso

ERC()
