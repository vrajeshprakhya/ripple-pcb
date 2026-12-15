from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")

# CAN External Interface
can_txd_ext = Net("CAN_TXD")
can_rxd_ext = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# Isolation Domains
gnd_p_hs = Net("GND_P_HS")
gnd_p_ls = Net("GND_P_LS")
gnd_s_hs = Net("GND_S_HS")
gnd_s_ls = Net("GND_S_LS")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- Power Supply (3.3V for MCU) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
u_buck[5] += NC
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="1k")
u_buck[4] += r_fb1[1]
r_fb1[2] += r_fb2[1]
r_fb2[2] += gnd
u_buck[2] += vdd_3v3
c_boot = C_0805(value="100nF")
u_buck[6] += c_boot[1]
c_boot[2] += u_buck[2]

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3
mcu[8] += gnd
mcu[44] += gnd # BOOT0
mcu[7] += vdd_3v3 # NRST
mcu[1] += NC # VBAT
mcu[2, 3, 4, 5, 6] += NC
mcu[11, 12, 13, 14, 15, 16, 17] += NC
mcu[18, 19, 20] += NC
mcu[21, 22] += NC
mcu[25, 26, 27, 28] += NC
mcu[34, 37, 38, 39, 40, 41, 42, 43, 45, 46] += NC

# --- CAN Transceiver ---
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_3v3
can_trv[2] += gnd
can_trv[8] += gnd
can_trv[1] += mcu[33] # CAN_TX
can_trv[4] += mcu[32] # CAN_RX
can_trv[7] += can_h
can_trv[6] += can_l
can_trv[5] += NC # VREF
# Connect external nets for ERC
can_txd_ext += mcu[33]
can_rxd_ext += mcu[32]

# --- Current Sense ---
ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += vdd_3v3
ina[2, 4] += gnd
ina[7, 3] += gnd
ina[5] += mcu[10]
r_shunt = R_0805(value="10m")
vin += r_shunt[1]
r_shunt[2] += ina[8]
ina[1] += Net("P_BRIDGE_IN")

# --- DAB Power Stage ---
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
xfmr[1,2,3] += Net("PRI_1")
xfmr[4,5,6] += Net("PRI_2")
xfmr[7,8,9] += Net("SEC_1")
xfmr[10,11,12] += Net("SEC_2")

l_leak = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_leak[1,2,3,4,5,6] += Net("PRI_1")
l_leak[7,8,9,10,11,12] += Net("P_BRIDGE_IN")

# Primary Bridge
q_p1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p1[2] += vin
q_p1[3] += gnd_p_hs
q_p2[2] += vin
q_p2[3] += gnd_p_ls
q_p3[2] += Net("P_BRIDGE_IN")
q_p3[3] += gnd_p_hs
q_p4[2] += Net("P_BRIDGE_IN")
q_p4[3] += gnd_p_ls

# Secondary Bridge
q_s1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s1[2] += vout
q_s1[3] += gnd_s_hs
q_s2[2] += vout
q_s2[3] += gnd_s_ls
q_s3[2] += Net("S_BRIDGE_IN")
q_s3[3] += gnd_s_hs
q_s4[2] += Net("S_BRIDGE_IN")
q_s4[3] += gnd_s_ls

xfmr[1,2,3] += q_p1[3]
xfmr[4,5,6] += q_p2[3]
xfmr[7,8,9] += q_s1[3]
xfmr[10,11,12] += q_s2[3]

# --- Gate Drivers and Isolated Power ---
def add_driver_circuit(mcu_pin, q_high, q_low, gnd_ref, v_in_iso):
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso[1] += v_in_iso
    iso[2] += gnd
    iso[7] += drv[5]
    iso[6] += gnd_ref
    iso[5] += drv[8]
    drv[15] += vdd_3v3
    drv[9] += gnd
    drv[3] += gnd_ref
    drv[10] += mcu_pin
    drv[14] += vdd_3v3
    # Mark unused driver pins NC
    drv[1, 2, 7, 11, 12, 13, 16] += NC
    rg_h = R_0805(value="10")
    rg_l = R_0805(value="10")
    drv[4] += rg_h[1]
    rg_h[2] += q_high[1]
    drv[6] += rg_l[1]
    rg_l[2] += q_low[1]
    c_dec = C_0805(value="100nF")
    drv[5] += c_dec[1]
    c_dec[2] += gnd_ref
    return drv

add_driver_circuit(mcu[29], q_p1, q_p3, gnd_p_hs, vin)
add_driver_circuit(mcu[30], q_p2, q_p4, gnd_p_ls, vin)
add_driver_circuit(mcu[31], q_s1, q_s3, gnd_s_hs, vin)
add_driver_circuit(mcu[32], q_s2, q_s4, gnd_s_ls, vin)

# DC Link Caps
c_dc1 = C_FILM(value="1uF")
c_dc1[1] += vin
c_dc1[2] += gnd
c_dc2 = C_FILM(value="1uF")
c_dc2[1] += vout
c_dc2[2] += gnd_s_ls

ERC()
