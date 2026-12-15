from skidl import *

# --- Nets ---
vin = Net("VIN")        # 400V Input
vout = Net("VOUT")      # 400V Output
v_aux = Net("V_AUX")    # Auxiliary Low Voltage Rail (e.g. 12V)
gnd = Net("GND")        # Logic Ground
vdd_3v3 = Net("VDD_3V3")

# Isolation Domains
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# External Interface Nets
can_tx_ext = Net("CAN_TXD")
can_rx_ext = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- Power Supply (Buck for MCU) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += v_aux 
u_buck[1] += gnd
u_buck[2] += Net("BUCK_SW")
u_buck[4] += Net("BUCK_FB")
u_buck[5] += NC
u_buck[6] += Net("BUCK_BOOT")

# Decoupling for Buck VIN
c_buck_vin = C_0805(value="100nF")
c_buck_vin[1] += v_aux
c_buck_vin[2] += gnd

l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
l_buck[1] += u_buck[2]
l_buck[2] += vdd_3v3

c_buck_out = C_0805(value="100uF")
c_buck_out[1] += vdd_3v3
c_buck_out[2] += gnd

r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vdd_3v3 += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3
mcu[8] += gnd
mcu[44] += gnd 
mcu[7] += vdd_3v3 
mcu[1] += NC # VBAT
mcu[2, 3, 4, 5, 6] += NC 
mcu[13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 34, 37, 38, 39, 40, 41, 43] += NC

# --- CAN Transceiver ---
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_3v3
can_trv[2] += gnd
can_trv[8] += gnd 
can_trv[1] += mcu[33] # PA12 -> TXD
can_trv[4] += mcu[32] # PA11 -> RXD
can_trv[7] += can_h
can_trv[6] += can_l
can_trv[5] += NC # VREF

can_tx_ext += mcu[33]
can_rx_ext += can_trv[4]

c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd_3v3
c_can_dec[2] += gnd

# --- Current Sense ---
# Shunt resistor to fix "missing shunt" error
r_shunt = R_0805(value="10m") 
r_shunt[1] += vin
r_shunt[2] += Net("SHUNT_LOW")

ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += v_aux # Powered by Aux
ina[2, 4] += gnd
ina[7, 3] += gnd 
ina[8] += vin # sense_plus
ina[1] += Net("SHUNT_LOW") # sense_minus
ina[5] += mcu[10] # PA0 (ADC)

c_ina_dec = C_0805(value="100nF")
c_ina_dec[1] += v_aux
c_ina_dec[2] += gnd

# --- DAB Power Stage ---
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
xfmr[1, 2, 3] += Net("PRI_NODE_A")
xfmr[4, 5, 6] += Net("PRI_NODE_B")
xfmr[7, 8, 9] += Net("SEC_NODE_A")
xfmr[10, 11, 12] += Net("SEC_NODE_B")

l_leak = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_leak[1, 2, 3, 4, 5, 6] += Net("SHUNT_LOW")
l_leak[7, 8, 9, 10, 11, 12] += Net("PRI_BUS")

q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q1[2] += Net("PRI_BUS"); q1[3] += Net("PRI_NODE_A")
q2[2] += Net("PRI_NODE_A"); q2[3] += gnd_pri
q3[2] += Net("PRI_BUS"); q3[3] += Net("PRI_NODE_B")
q4[2] += Net("PRI_NODE_B"); q4[3] += gnd_pri

q5 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q6 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q7 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q8 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q5[2] += vout; q5[3] += Net("SEC_NODE_A")
q6[2] += Net("SEC_NODE_A"); q6[3] += gnd_sec
q7[2] += vout; q7[3] += Net("SEC_NODE_B")
q8[2] += Net("SEC_NODE_B"); q8[3] += gnd_sec

# --- Isolated Drivers & Power ---
def add_driver_circuit(mcu_pin_h, mcu_pin_l, q_h, q_l, gnd_iso):
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    
    iso_pwr[1] += v_aux 
    iso_pwr[2] += gnd
    iso_pwr[7] += drv[5] # VDD
    iso_pwr[6] += gnd_iso # 0V
    iso_pwr[5] += drv[8] # VEE
    
    # Decoupling for MGJ2D Primary VDD
    c_iso_pri = C_0805(value="100nF")
    c_iso_pri[1] += v_aux
    c_iso_pri[2] += gnd
    
    drv[15] += vdd_3v3
    drv[9] += gnd
    drv[10] += mcu_pin_h
    drv[11] += mcu_pin_l
    drv[14] += vdd_3v3
    drv[3] += gnd_iso
    
    drv[1, 2, 7, 12, 13, 16] += NC
    
    rg_h = R_0805(value="10")
    rg_l = R_0805(value="10")
    drv[4] += rg_h[1]; rg_h[2] += q_h[1]
    drv[6] += rg_l[1]; rg_l[2] += q_l[1]
    
    c_drv_dec = C_0805(value="100nF")
    c_drv_dec[1] += drv[5]
    c_drv_dec[2] += gnd_iso
    return drv

add_driver_circuit(mcu[29], mcu[42], q1, q2, gnd_pri) 
add_driver_circuit(mcu[30], mcu[45], q3, q4, gnd_pri) 
add_driver_circuit(mcu[31], mcu[46], q5, q6, gnd_sec) 
add_driver_circuit(mcu[11], mcu[12], q7, q8, gnd_sec) 

c_vin_bulk = C_film(value="1uF")
c_vin_bulk[1] += vin
c_vin_bulk[2] += gnd_pri

c_vout_bulk = C_film(value="1uF")
c_vout_bulk[1] += vout
c_vout_bulk[2] += gnd_sec

ERC()
