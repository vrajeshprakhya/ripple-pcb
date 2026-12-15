from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND") # Primary Logic GND
vdd_3v3 = Net("VDD_3V3")

# Isolated Power Nets
vdd_drv_pri = Net("VDD_DRV_PRI")
gnd_drv_pri = Net("GND_DRV_PRI")
vee_drv_pri = Net("VEE_DRV_PRI")

vdd_drv_sec = Net("VDD_DRV_SEC")
gnd_drv_sec = Net("GND_DRV_SEC")
vee_drv_sec = Net("VEE_DRV_SEC")

# Power Grounds
gnd_pri_pwr = Net("GND_PRI_PWR")
gnd_sec_pwr = Net("GND_SEC_PWR")

# Communication
can_tx = Net("CAN_TXD")
can_rx = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_power = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")

# --- Auxiliary Power (3.3V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
u_buck[5] += NC
u_buck[6] += C_0805(value="100nF")[1]
C_0805(value="100nF")[2] += u_buck[2] # Boot cap
u_buck[2] += L_power(value="4.7uH")[1]
L_power(value="4.7uH")[2] += vdd_3v3
u_buck[4] += R_0805(value="10k")[1]
R_0805(value="10k")[2] += R_0805(value="2.2k")[1]
R_0805(value="2.2k")[2] += gnd

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3
mcu[8] += gnd
mcu[44] += gnd # BOOT0
mcu[7] += vdd_3v3 # NRST pullup

# CAN Interface
can_trans = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trans[3] += vdd_3v3
can_trans[2] += gnd
can_trans[8] += gnd # High speed
can_trans[1] += mcu[33] # PA12 TX
can_trans[4] += mcu[32] # PA11 RX
can_trans[7] += can_h
can_trans[6] += can_l

# --- Current Sensing ---
ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += vdd_3v3
ina[2, 4] += gnd
ina[7, 3] += gnd
ina[8] += vin # Simplified sense
ina[1] += gnd_pri_pwr
ina[5] += mcu[10] # PA0 ADC

# --- DAB Power Stage ---
# Primary Bridge
q_p1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# Secondary Bridge
q_s1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# Primary H-Bridge Connections
vin += q_p1[2]
vin += q_p3[2]
q_p1[3] += q_p2[2]
q_p3[3] += q_p4[2]
q_p2[3] += gnd_pri_pwr
q_p4[3] += gnd_pri_pwr

# Secondary H-Bridge Connections
vout += q_s1[2]
vout += q_s3[2]
q_s1[3] += q_s2[2]
q_s3[3] += q_s4[2]
q_s2[3] += gnd_sec_pwr
q_s4[3] += gnd_sec_pwr

# Transformer and Inductors
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
# Primary side
xfmr[1,2,3] += q_p1[3]
xfmr[4,5,6] += q_p3[3]
# Secondary side
xfmr[7,8,9] += q_s1[3]
xfmr[10,11,12] += q_s3[3]

# DC Link Caps
C_film(value="1uF")[1] += vin
C_film(value="1uF")[2] += gnd_pri_pwr
C_film(value="1uF")[1] += vout
C_film(value="1uF")[2] += gnd_sec_pwr

# --- Gate Drivers & Isolated Power ---
def setup_driver(mcu_pin_h, mcu_pin_l, q_h, q_l, vdd_iso, gnd_iso, vee_iso):
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vdd_3v3
    drv[9] += gnd
    drv[14] += vdd_3v3
    drv[10] += mcu_pin_h
    drv[11] += mcu_pin_l
    drv[5] += vdd_iso
    drv[3] += gnd_iso
    drv[8] += vee_iso
    # Gate resistors
    rg_h = R_0805(value="10")
    rg_l = R_0805(value="10")
    drv[4] += rg_h[1]
    rg_h[2] += q_h[1]
    drv[6] += rg_l[1]
    rg_l[2] += q_l[1]
    # Local decoupling
    C_0805(value="100nF")[1] += vdd_iso
    C_0805(value="100nF")[2] += gnd_iso
    return drv

# Isolated Power Supplies
iso_p1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_p1[1] += vin
iso_p1[2] += gnd_pri_pwr
iso_p1[7] += vdd_drv_pri
iso_p1[6] += gnd_drv_pri
iso_p1[5] += vee_drv_pri

iso_p2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_p2[1] += vin
iso_p2[2] += gnd_pri_pwr
iso_p2[7] += vdd_drv_sec
iso_p2[6] += gnd_drv_sec
iso_p2[5] += vee_drv_sec

# Instantiate Drivers
setup_driver(mcu[29], mcu[42], q_p1, q_p2, vdd_drv_pri, gnd_drv_pri, vee_drv_pri) # PA8, PB6
setup_driver(mcu[45], mcu[46], q_p3, q_p4, vdd_drv_pri, gnd_drv_pri, vee_drv_pri) # PB8, PB9
setup_driver(mcu[11], mcu[12], q_s1, q_s2, vdd_drv_sec, gnd_drv_sec, vee_drv_sec) # PA1, PA2
setup_driver(mcu[13], mcu[14], q_s3, q_s4, vdd_drv_sec, gnd_drv_sec, vee_drv_sec) # PA3, PA4

# Final Decoupling for MCU
C_0805(value="100nF")[1] += vdd_3v3
C_0805(value="100nF")[2] += gnd

ERC()
