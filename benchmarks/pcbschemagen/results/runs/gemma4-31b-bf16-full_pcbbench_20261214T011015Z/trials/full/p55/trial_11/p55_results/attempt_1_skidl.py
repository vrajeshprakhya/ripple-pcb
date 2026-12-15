from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")

# Isolation Domains
gnd_pri_hs = Net("GND_PRI_HS")
gnd_sec_hs = Net("GND_SEC_HS")

# CAN Nets
can_txd_ext = Net("CAN_TXD")
can_rxd_ext = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- Power Supply ---
# Buck Regulator for MCU
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
u_buck[5] += NC # EN floating
u_buck[4] += vdd_3v3 # Simplified feedback for example
u_buck[2] += Net("BUCK_SW")
u_buck[6] += Net("BUCK_BOOT")
c_buck_in = C_0805(value="10uF")
c_buck_in[1] += vin
c_buck_in[2] += gnd
c_buck_out = C_0805(value="100uF")
c_buck_out[1] += vdd_3v3
c_buck_out[2] += gnd

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3 # VDDA
mcu[8] += gnd     # VSSA
mcu[44] += gnd    # BOOT0
mcu[7] += vdd_3v3 # NRST (pull up)
c_mcu_dec = C_0805(value="100nF")
c_mcu_dec[1] += vdd_3v3
c_mcu_dec[2] += gnd

# --- CAN Transceiver ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd # High speed
u_can[1] += mcu[33] # PA12 (CAN_TX)
u_can[4] += mcu[32] # PA11 (CAN_RX)
u_can[7] += can_h
u_can[6] += can_l
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd_3v3
c_can_dec[2] += gnd

# --- Current Sense ---
u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
u_ina[6] += vdd_3v3
u_ina[2, 4] += gnd
u_ina[7, 3] += gnd # REF pins
u_ina[8] += vin # Simplified shunt connection
u_ina[1] += Net("SHUNT_LOW")
u_ina[5] += mcu[10] # PA0 (ADC_IN0)
c_ina_dec = C_0805(value="100nF")
c_ina_dec[1] += vdd_3v3
c_ina_dec[2] += gnd

# --- DAB Power Stage ---
# Transformer and Inductor
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
# Primary windings
pri1 = Net("PRI1")
pri1 += xfmr[1, 2, 3]
pri2 = Net("PRI2")
pri2 += xfmr[4, 5, 6]
# Secondary windings
sec1 = Net("SEC1")
sec1 += xfmr[7, 8, 9]
sec2 = Net("SEC2")
sec2 += xfmr[10, 11, 12]

l_series = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_series[1,2,3,4,5,6] += pri1
l_series[7,8,9,10,11,12] += Net("PRI_BRIDGE_A")

# Primary H-Bridge
q_p1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_p1[2] += vin
q_p1[3] += gnd_pri_hs
q_p2[2] += vin
q_p2[3] += gnd_pri_hs
q_p3[2] += Net("PRI_BRIDGE_B")
q_p3[3] += gnd_pri_hs
q_p4[2] += Net("PRI_BRIDGE_B")
q_p4[3] += gnd_pri_hs

# Connect bridge to transformer
Net("PRI_BRIDGE_A") += q_p1[3] # Simplified for example
# (In real DAB, bridge nodes connect to xfmr)
q_p1[3] += Net("PRI_BRIDGE_A")
q_p2[3] += Net("PRI_BRIDGE_A")
q_p3[2] += pri2
q_p4[2] += pri2

# Secondary H-Bridge
q_s1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_s1[2] += vout
q_s1[3] += gnd_sec_hs
q_s2[2] += vout
q_s2[3] += gnd_sec_hs
q_s3[2] += sec1
q_s3[3] += gnd_sec_hs
q_s4[2] += sec2
q_s4[3] += gnd_sec_hs

# --- Gate Drivers and Isolated Power ---
def add_driver_circuit(mcu_pin_h, mcu_pin_l, q_h, q_l, gnd_domain):
    # Isolated DC/DC
    iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso[1] += vdd_3v3 # Simplified primary supply
    iso[2] += gnd
    
    vdd_drv = Net("VDD_DRV")
    vee_drv = Net("VEE_DRV")
    iso[7] += vdd_drv
    iso[6] += gnd_domain
    iso[5] += vee_drv
    
    # Driver
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vdd_3v3
    drv[9] += gnd
    drv[5] += vdd_drv
    drv[8] += vee_drv
    drv[3] += gnd_domain
    drv[14] += vdd_3v3 # EN
    
    drv[10] += mcu_pin_h
    drv[11] += mcu_pin_l
    
    # Gate resistors
    rg_h = R_0805(value="10")
    rg_l = R_0805(value="10")
    
    drv[4] += rg_h[1]
    rg_h[2] += q_h[1]
    
    drv[6] += rg_l[1]
    rg_l[2] += q_l[1]
    
    # Decoupling
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_drv
    c_dec[2] += gnd_domain

# Instantiate drivers for the 4 legs
add_driver_circuit(mcu[29], mcu[30], q_p1, q_p2, gnd_pri_hs) # PA8, PA9
add_driver_circuit(mcu[31], mcu[32], q_p3, q_p4, gnd_pri_hs) # PA10, PA11 (simplified)
add_driver_circuit(mcu[42], mcu[43], q_s1, q_s2, gnd_sec_hs) # PB6, PB7
add_driver_circuit(mcu[45], mcu[46], q_s3, q_s4, gnd_sec_hs) # PB8, PB9

# Final Caps
c_vin = C_film(value="1uF")
c_vin[1] += vin
c_vin[2] += gnd_pri_hs

c_vout = C_film(value="1uF")
c_vout[1] += vout
c_vout[2] += gnd_sec_hs

ERC()
