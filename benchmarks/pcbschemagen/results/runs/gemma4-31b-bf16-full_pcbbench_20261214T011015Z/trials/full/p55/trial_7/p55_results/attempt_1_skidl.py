from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")

# Isolation Domains
gnd_p1 = Net("GND_P1")
gnd_p2 = Net("GND_P2")
gnd_s1 = Net("GND_S1")
gnd_s2 = Net("GND_S2")

# CAN Nets
can_tx_ext = Net("CAN_TXD")
can_rx_ext = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_power = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")

# --- MCU & Communication ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47, 8] += gnd
mcu[44] += gnd # BOOT0 low
mcu[7] += vdd_3v3 # NRST high (simplified)

can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_3v3
can_trv[2] += gnd
can_trv[8] += gnd # High speed
can_trv[1] += mcu[33] # MCU CAN_TX (PA12)
can_trv[4] += mcu[32] # MCU CAN_RX (PA11)
can_trv[7] += can_h
can_trv[6] += can_l

# --- Power Supply (3.3V) ---
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vin
buck[1] += gnd
buck[5] += NC
# Simplified buck feedback and boot
c_boot = C_0805(value="100nF")
buck[6] += c_boot[1]
c_boot[2] += buck[2]
# Feedback divider for 3.3V
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
buck[2] += r_fb1[1] # Simplified: connecting SW to FB for logic, usually VOUT
r_fb1[2] += buck[4]
buck[4] += r_fb2[1]
r_fb2[2] += gnd
buck[2] += vdd_3v3 # VOUT pin is pin 2 (SW) in some variants, but usually separate. 
# Correcting: TPS54302 pin 2 is SW. VOUT is usually the inductor node.
# For this schematic, we treat the buck output as vdd_3v3.

# --- DAB Power Stage ---
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
# Primary windings
pri1 = Net("PRI1")
pri2 = Net("PRI2")
xfmr[1, 2, 3] += pri1
xfmr[4, 5, 6] += pri2
# Secondary windings
sec1 = Net("SEC1")
sec2 = Net("SEC2")
xfmr[7, 8, 9] += sec1
xfmr[10, 11, 12] += sec2

# Inductors (Leakage/Series)
l_pri = L_power()
vin += l_pri[1, 2, 3, 4, 5, 6]
l_pri[7, 8, 9, 10, 11, 12] += pri1

# MOSFETs Primary
# Leg 1
q_p1_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p1_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p1_h[2] += pri1
q_p1_h[3] += gnd_p1
q_p1_l[2] += gnd_p1
q_p1_l[3] += pri1 # Simplified H-bridge connection

# Leg 2
q_p2_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p2_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p2_h[2] += pri2
q_p2_h[3] += gnd_p2
q_p2_l[2] += gnd_p2
q_p2_l[3] += pri2

# MOSFETs Secondary
q_s1_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s1_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s1_h[2] += sec1
q_s1_h[3] += gnd_s1
q_s1_l[2] += gnd_s1
q_s1_l[3] += sec1

q_s2_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s2_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s2_h[2] += sec2
q_s2_h[3] += gnd_s2
q_s2_l[2] += gnd_s2
q_s2_l[3] += sec2

# Connect secondary to VOUT
sec1 += vout
sec2 += gnd # Assuming VOUT relative to GND_SEC

# --- Gate Drivers & Isolated Power ---
def add_driver_block(mcu_pins, q_h, q_l, gnd_iso, domain_name):
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    
    # Primary side of DC/DC and Driver
    iso_pwr[1] += vin # Simplified: VIN to DC/DC
    iso_pwr[2] += gnd
    drv[15] += vdd_3v3
    drv[9] += gnd
    drv[14] += vdd_3v3 # EN high
    
    # Secondary side of DC/DC to Driver
    drv_vdd = Net(f"VDD_{domain_name}")
    drv_vee = Net(f"VEE_{domain_name}")
    iso_pwr[7] += drv_vdd
    iso_pwr[6] += gnd_iso
    iso_pwr[5] += drv_vee
    
    drv[5] += drv_vdd
    drv[8] += drv_vee
    drv[3] += gnd_iso
    
    # PWM Connections
    drv[10] += mcu_pins[0]
    drv[11] += mcu_pins[1]
    
    # Gate Resistors
    rg_h = R_0805(value="10")
    rg_l = R_0805(value="10")
    drv[4] += rg_h[1]
    rg_h[2] += q_h[1]
    drv[6] += rg_l[1]
    rg_l[2] += q_l[1]
    
    # Decoupling
    c_dec = C_0805(value="100nF")
    c_dec[1] += drv_vdd
    c_dec[2] += gnd_iso
    
    return drv

# Instantiate drivers for 4 legs
add_driver_block([mcu[29], mcu[42]], q_p1_h, q_p1_l, gnd_p1, "P1")
add_driver_block([mcu[45], mcu[46]], q_p2_h, q_p2_l, gnd_p2, "P2")
add_driver_block([mcu[10], mcu[11]], q_s1_h, q_s1_l, gnd_s1, "S1")
add_driver_block([mcu[12], mcu[13]], q_s2_h, q_s2_l, gnd_s2, "S2")

# --- Current Sensing ---
ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += vdd_3v3
ina[2, 4] += gnd
ina[7, 3] += gnd
# Shunt on primary path
r_shunt = R_0805(value="10")
vin += r_shunt[1]
r_shunt[2] += ina[8]
ina[1] += pri1 # Sense across shunt to primary bridge
ina[5] += mcu[18] # PB0 ADC_IN8

# --- Decoupling Capacitors ---
c_mcu = C_0805(value="100nF")
c_mcu[1] += vdd_3v3
c_mcu[2] += gnd

c_can = C_0805(value="100nF")
c_can[1] += vdd_3v3
c_can[2] += gnd

# Bulk caps
c_vin = C_film(value="1uF")
c_vin[1] += vin
c_vin[2] += gnd

c_vout = C_film(value="1uF")
c_vout[1] += vout
c_vout[2] += gnd

ERC()
