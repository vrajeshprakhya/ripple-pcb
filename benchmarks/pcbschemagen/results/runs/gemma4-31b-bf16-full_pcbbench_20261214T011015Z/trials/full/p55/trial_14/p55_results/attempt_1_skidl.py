from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")

# CAN Nets
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# Isolated Grounds
gnd_p_hs = Net("GND_P_HS")
gnd_p_ls = Net("GND_P_LS")
gnd_s_hs = Net("GND_S_HS")
gnd_s_ls = Net("GND_S_LS")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- Power Supply (Buck) ---
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vin
buck[1] += gnd
buck[5] += NC
# Simple buck config: assume external components for inductor/cap
# Vout of buck is vdd_3v3
buck[4] += vdd_3v3 # Simplified feedback for example
# Decoupling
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
mcu[44] += gnd # BOOT0
mcu[7] += vdd_3v3 # NRST pullup
mcu[1] += vdd_3v3 # VBAT

# CAN connections
mcu[33] += can_txd # PA12 CAN_TX
mcu[32] += can_rxd # PA11 CAN_RX

# --- CAN Transceiver ---
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_3v3
can_trv[2] += gnd
can_trv[8] += gnd # High speed
can_trv[1] += can_txd
can_trv[4] += can_rxd
can_trv[7] += can_h
can_trv[6] += can_l
c_can = C_0805(value="100nF")
c_can[1] += vdd_3v3
c_can[2] += gnd

# --- Current Sense ---
ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += vdd_3v3
ina[2, 4] += gnd
ina[7, 3] += gnd # REF pins
ina[5] += mcu[10] # Output to PA0 (ADC)
# Shunt connection: VIN -> R_shunt -> Bridge
r_shunt = R_0805(value="10m")
vin += r_shunt[1]
vin_bridge = Net("VIN_BRIDGE")
r_shunt[2] += vin_bridge
ina[8] += r_shunt[1]
ina[1] += r_shunt[2]

# --- DAB Bridges ---
# Primary Bridge
q_p1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_p1[2] += vin_bridge
q_p2[3] += gnd_p_hs
q_p1[3] += q_p2[2] # Midpoint P1

q_p3[2] += q_p1[3] # Bridge connection
q_p4[3] += gnd_p_hs
q_p3[3] += q_p4[2] # Midpoint P2

# Secondary Bridge
q_s1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_s1[2] += vout
q_s2[3] += gnd_s_hs
q_s1[3] += q_s2[2]

q_s3[2] += q_s1[3]
q_s4[3] += gnd_s_hs
q_s3[3] += q_s4[2]

# Transformer and Inductor
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
# Pri 1 (1-3), Pri 2 (4-6), Sec 1 (7-9), Sec 2 (10-12)
xfmr[1,2,3] += q_p1[3]
xfmr[4,5,6] += q_p3[3]
xfmr[7,8,9] += q_s1[3]
xfmr[10,11,12] += q_s3[3]

l_leak = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_leak[1,2,3,4,5,6] += q_p1[3]
l_leak[7,8,9,10,11,12] += xfmr[1,2,3]

# --- Gate Drivers and Isolated Power ---
def add_driver_circuit(mcu_pins, q_high, q_low, gnd_iso, pwr_net):
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    
    # Power
    iso_pwr[1] += vdd_3v3
    iso_pwr[2] += gnd
    iso_pwr[7] += drv[5] # VDD
    iso_pwr[6] += gnd_iso # 0V
    iso_pwr[5] += drv[8] # VEE
    
    # Driver Logic
    drv[15] += vdd_3v3
    drv[9] += gnd
    drv[3] += gnd_iso
    drv[14] += vdd_3v3 # EN
    drv[10] += mcu_pins[0]
    drv[11] += mcu_pins[1]
    
    # Gate Resistors
    rg_h = R_0805(value="10")
    rg_l = R_0805(value="10")
    drv[4] += rg_h[1]
    rg_h[2] += q_high[1]
    drv[6] += rg_l[1]
    rg_l[2] += q_low[1]
    
    # Decoupling
    cd = C_0805(value="100nF")
    cd[1] += drv[5]
    cd[2] += gnd_iso
    return drv

# Primary Drivers
add_driver_circuit([mcu[29], mcu[30]], q_p1, q_p2, gnd_p_hs, vdd_3v3)
add_driver_circuit([mcu[31], mcu[42]], q_p3, q_p4, gnd_p_hs, vdd_3v3)
# Secondary Drivers
add_driver_circuit([mcu[45], mcu[46]], q_s1, q_s2, gnd_s_hs, vdd_3v3)
add_driver_circuit([mcu[11], mcu[12]], q_s3, q_s4, gnd_s_hs, vdd_3v3)

# DC Link Caps
c_in = C_film(value="1uF")
c_in[1] += vin
c_in[2] += gnd
c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += gnd_s_hs

ERC()
