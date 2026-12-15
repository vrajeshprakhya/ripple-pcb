from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")
vdd_12v = Net("VDD_12V")

# Isolation Domains
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# External Interfaces
can_tx_ext = Net("CAN_TXD")
can_rx_ext = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47, 8] += gnd
mcu[9] += vdd_3v3 # VDDA
mcu[1] += vdd_3v3 # VBAT
mcu[44] += gnd    # BOOT0
mcu[7] += vdd_3v3 # NRST

# MCU Decoupling (Need at least 2)
c_mcu_dec1 = C_0805(value="100nF")
c_mcu_dec1[1] += vdd_3v3
c_mcu_dec1[2] += gnd
c_mcu_dec2 = C_0805(value="100nF")
c_mcu_dec2[1] += vdd_3v3
c_mcu_dec2[2] += gnd

# Mark unused MCU pins NC
mcu_used = [24, 36, 48, 23, 35, 47, 8, 9, 1, 44, 7, 26, 25, 29, 30, 31, 32, 33, 34, 37, 38, 10]
for pin in range(1, 49):
    if pin not in mcu_used:
        mcu[pin] += Net(f"NC_MCU_{pin}")

# --- CAN Transceiver ---
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_3v3
can_trv[2] += gnd
can_trv[8] += gnd
can_trv[1] += can_tx_ext
can_trv[4] += can_rx_ext
can_trv[7] += can_h
can_trv[6] += can_l
can_trv[5] += Net("NC_CAN_VREF")

mcu[26] += can_tx_ext
mcu[25] += can_rx_ext

# --- Buck Regulator (Corrected Topology) ---
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vdd_12v
buck[1] += gnd
buck[5] += Net("NC_BUCK_EN")

# Buck Input Decoupling
c_buck_vin = C_0805(value="100nF")
c_buck_vin[1] += vdd_12v
c_buck_vin[2] += gnd

# Buck LC Filter
sw_net = Net("BUCK_SW")
buck[2] += sw_net
l_buck = L_0805(value="4.7uH")
sw_net += l_buck[1]
l_buck[2] += vdd_3v3

# Buck Output Cap
c_buck_out = C_0805(value="10uF")
c_buck_out[1] += vdd_3v3
c_buck_out[2] += gnd

# Feedback
rfb1 = R_0805(value="100k")
rfb2 = R_0805(value="10k")
buck[4] += rfb1[1]
rfb1[2] += rfb2[1]
rfb2[2] += gnd

# Bootstrap
c_boot = C_0805(value="100nF")
buck[6] += c_boot[1]
c_boot[2] += sw_net

# --- Current Sensing (Corrected Shunt) ---
ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += vdd_3v3
ina[2, 4] += gnd
ina[7, 3] += gnd
# Shunt Resistor between IN+ and IN-
r_shunt = R_0805(value="10m")
vin += r_shunt[1]
r_shunt[2] += ina[1] # IN-
ina[8] += r_shunt[1] # IN+ (Connects to supply side)
ina[5] += mcu[10]

# --- DAB Power Stage ---
q1_p = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2_p = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q3_p = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q4_p = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

vin += q1_p[2]
vin += q3_p[2]
q1_p[3] += q2_p[2]
q3_p[3] += q4_p[2]
q2_p[3] += gnd_pri
q4_p[3] += gnd_pri

pri_node_a = Net("PRI_A")
pri_node_b = Net("PRI_B")
pri_node_a += q1_p[3]
pri_node_b += q3_p[3]

xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
xfmr[1, 2, 3] += pri_node_a
xfmr[4, 5, 6] += pri_node_b

l_res = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_res[1, 2, 3, 4, 5, 6] += pri_node_a
l_res[7, 8, 9, 10, 11, 12] += Net("L_OUT")

q1_s = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2_s = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q3_s = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q4_s = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

vout += q1_s[2]
vout += q3_s[2]
q1_s[3] += q2_s[2]
q3_s[3] += q4_s[2]
q2_s[3] += gnd_sec
q4_s[3] += gnd_sec

xfmr[7, 8, 9] += q1_s[3]
xfmr[10, 11, 12] += q3_s[3]

# --- Isolated Gate Drivers ---
def add_driver(mcu_pin_h, mcu_pin_l, q_h, q_l, domain_gnd, idx):
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    
    drv[15] += vdd_3v3
    drv[9] += gnd
    drv[14] += vdd_3v3
    
    # Isolated Power + Decoupling
    iso_pwr[1] += vdd_12v
    iso_pwr[2] += gnd
    c_iso_dec = C_0805(value="100nF")
    c_iso_dec[1] += vdd_12v
    c_iso_dec[2] += gnd
    
    iso_pwr[7] += drv[5]
    iso_pwr[6] += domain_gnd
    iso_pwr[5] += drv[8]
    
    drv[10] += mcu_pin_h
    drv[11] += mcu_pin_l
    
    rg_h = R_0805(value="10")
    rg_l = R_0805(value="10")
    drv[4] += rg_h[1]
    rg_h[2] += q_h[1]
    drv[6] += rg_l[1]
    rg_l[2] += q_l[1]
    
    drv[3] += domain_gnd
    
    # NC Pins
    drv[1] += Net(f"NC_DRV_{idx}_1")
    drv[2] += Net(f"NC_DRV_{idx}_2")
    drv[7] += Net(f"NC_DRV_{idx}_7")
    drv[12] += Net(f"NC_DRV_{idx}_12")
    drv[13] += Net(f"NC_DRV_{idx}_13")
    drv[16] += Net(f"NC_DRV_{idx}_16")
    
    cd = C_0805(value="100nF")
    cd[1] += drv[5]
    cd[2] += domain_gnd
    return drv

add_driver(mcu[29], mcu[30], q1_p, q2_p, gnd_pri, 1)
add_driver(mcu[31], mcu[32], q3_p, q4_p, gnd_pri, 2)
add_driver(mcu[33], mcu[34], q1_s, q2_s, gnd_sec, 3)
add_driver(mcu[37], mcu[38], q3_s, q4_s, gnd_sec, 4)

# DC Link Caps
c_in = C_film(value="1uF")
c_in[1] += vin
c_in[2] += gnd_pri

c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += gnd_sec

ERC()
