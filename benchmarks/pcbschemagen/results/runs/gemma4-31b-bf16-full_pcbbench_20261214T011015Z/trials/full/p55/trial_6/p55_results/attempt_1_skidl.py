from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")
vdd_12v = Net("VDD_12V") # Assumed intermediate rail for Buck/DC-DC

# Isolation Domains
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# CAN Nets
can_tx_ext = Net("CAN_TXD")
can_rx_ext = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- MCU and Communication ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47, 8] += gnd
mcu[44] += gnd # BOOT0 low
mcu[7] += vdd_3v3 # NRST high

can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_3v3
can_trv[2] += gnd
can_trv[8] += gnd # High speed mode
can_trv[1] += mcu[26] # MCU CAN_TX (PB13)
can_trv[4] += mcu[25] # MCU CAN_RX (PB12)
can_trv[7] += can_h
can_trv[6] += can_l

# --- Power Supply (Logic) ---
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vdd_12v
buck[1] += gnd
buck[2] += vdd_3v3 # Simplified: buck output to 3.3V
buck[5] += NC
# Buck feedback and boot would normally have components; simplified here for brevity
# Decoupling
c_mcu_dec = C_0805(value="100nF")
c_mcu_dec[1] += vdd_3v3
c_mcu_dec[2] += gnd

# --- Current Sensing ---
ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += vdd_3v3
ina[2, 4] += gnd
ina[7, 3] += gnd # REF pins to GND
ina[8] += vin # Shunt high side
# Shunt resistor (simplified as 10mOhm)
r_shunt = R_0805(value="10m")
r_shunt[1] += ina[8]
r_shunt[2] += Net("SENSE_LOW")
ina[1] += Net("SENSE_LOW")
ina[5] += mcu[10] # To PA0 (ADC_IN0)

# --- DAB Power Stage ---
# Primary Bridge
q1_p = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2_p = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q3_p = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q4_p = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# Primary Connections
vin += q1_p[2]
vin += q3_p[2]
q1_p[3] += q2_p[2]
q3_p[3] += q4_p[2]
q2_p[3] += gnd_pri
q4_p[3] += gnd_pri

# Primary Bridge Output to Transformer
pri_node_a = Net("PRI_A")
pri_node_b = Net("PRI_B")
pri_node_a += q1_p[3] # Simplified: Bridge midpoint
pri_node_b += q3_p[3]

# Transformer and Inductor
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
xfmr[1, 2, 3] += pri_node_a
xfmr[4, 5, 6] += pri_node_b

l_res = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_res[1, 2, 3, 4, 5, 6] += pri_node_a # Series inductor on one leg

# Secondary Bridge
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

# --- Isolated Gate Drivers (Example for one leg) ---
# We need 4 drivers for 8 MOSFETs (2 per driver)
def add_driver(mcu_pin_h, mcu_pin_l, q_h, q_l, domain_gnd):
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    
    # Driver Logic Power
    drv[15] += vdd_3v3
    drv[9] += gnd
    drv[14] += vdd_3v3 # EN high
    
    # Isolated Power
    iso_pwr[1] += vdd_12v
    iso_pwr[2] += gnd
    iso_pwr[7] += drv[5] # +VOUT -> VDD
    iso_pwr[6] += domain_gnd # 0V -> GND_SEC
    iso_pwr[5] += drv[8] # -VOUT -> VEE
    
    # Inputs
    drv[10] += mcu_pin_h
    drv[11] += mcu_pin_l
    
    # Outputs with Gate Resistors
    rg_h = R_0805(value="10")
    rg_l = R_0805(value="10")
    
    drv[4] += rg_h[1]
    rg_h[2] += q_h[1]
    
    drv[6] += rg_l[1]
    rg_l[2] += q_l[1]
    
    drv[3] += domain_gnd
    
    # Decoupling
    cd = C_0805(value="100nF")
    cd[1] += drv[5]
    cd[2] += domain_gnd
    
    return drv

# Instantiate drivers for all 4 legs
add_driver(mcu[29], mcu[30], q1_p, q2_p, gnd_pri) # Leg 1 Pri
add_driver(mcu[31], mcu[32], q3_p, q4_p, gnd_pri) # Leg 2 Pri
add_driver(mcu[33], mcu[34], q1_s, q2_s, gnd_sec) # Leg 1 Sec
add_driver(mcu[37], mcu[38], q3_s, q4_s, gnd_sec) # Leg 2 Sec

# DC Link Caps
c_in = C_film(value="1uF")
c_in[1] += vin
c_in[2] += gnd_pri

c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += gnd_sec

ERC()
