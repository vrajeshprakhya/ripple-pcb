from skidl import *

# --- Nets ---
vin = Net("VIN")        # High voltage input 400V
vout = Net("VOUT")      # High voltage output 400V
gnd = Net("GND")        # Logic Ground
vdd_3v3 = Net("VDD_3V3")

# Isolation Domains
gnd_pri_l = Net("GND_PRI_L")
gnd_pri_h = Net("GND_PRI_H")
gnd_sec_l = Net("GND_SEC_L")
gnd_sec_h = Net("GND_SEC_H")

can_tx = Net("CAN_TXD")
can_rx = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- Power Supply (Buck for MCU) ---
# Assuming VIN for the buck is a separate 12V rail for simplicity in this schematic
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin # In real app, this would be a 12V aux rail
u_buck[1] += gnd
u_buck[2] += Net("BUCK_SW")
u_buck[4] += Net("BUCK_FB")
u_buck[5] += NC
u_buck[6] += Net("BUCK_BOOT")
l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
l_buck[1] += u_buck[2]
l_buck[2] += vdd_3v3
c_buck = C_0805(value="100uF")
c_buck[1] += vdd_3v3
c_buck[2] += gnd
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
mcu[44] += gnd # BOOT0
mcu[7] += vdd_3v3 # NRST pull-up

# --- CAN Transceiver ---
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_3v3
can_trv[2] += gnd
can_trv[8] += gnd # High speed
can_trv[1] += mcu[33] # PA12 -> TXD
can_trv[4] += mcu[32] # PA11 -> RXD
can_trv[7] += can_h
can_trv[6] += can_l
C_0805(value="100nF")([1, 2]) += (vdd_3v3, gnd)

# --- Current Sense ---
ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += vdd_3v3
ina[2, 4] += gnd
ina[7, 3] += gnd # REF pins
ina[8] += vin # Shunt high
ina[1] += Net("SHUNT_LOW")
ina[5] += mcu[10] # PA0 (ADC)
C_0805(value="100nF")([1, 2]) += (vdd_3v3, gnd)

# --- DAB Power Stage ---
# Primary Bridge
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
xfmr[1, 2, 3] += Net("PRI_NODE_A")
xfmr[4, 5, 6] += Net("PRI_NODE_B")
xfmr[7, 8, 9] += Net("SEC_NODE_A")
xfmr[10, 11, 12] += Net("SEC_NODE_B")

l_leak = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_leak[1, 2, 3, 4, 5, 6] += vin
l_leak[7, 8, 9, 10, 11, 12] += Net("PRI_BUS")

# Primary MOSFETs
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H") # P1 High
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H") # P1 Low
q3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H") # P2 High
q4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H") # P2 Low

q1[2] += Net("PRI_BUS")
q1[3] += Net("PRI_NODE_A")
q2[2] += Net("PRI_NODE_A")
q2[3] += gnd_pri_l
q3[2] += Net("PRI_BUS")
q3[3] += Net("PRI_NODE_B")
q4[2] += Net("PRI_NODE_B")
q4[3] += gnd_pri_l

# Secondary Bridge
q5 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q6 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q7 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q8 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q5[2] += vout
q5[3] += Net("SEC_NODE_A")
q6[2] += Net("SEC_NODE_A")
q6[3] += gnd_sec_l
q7[2] += vout
q7[3] += Net("SEC_NODE_B")
q8[2] += Net("SEC_NODE_B")
q8[3] += gnd_sec_l

# --- Isolated Drivers & Power ---
def add_driver_circuit(mcu_pin_h, mcu_pin_l, q_h, q_l, gnd_iso):
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    
    # Power
    iso_pwr[1] += vin # Assuming aux
    iso_pwr[2] += gnd
    iso_pwr[7] += drv[5] # VDD
    iso_pwr[6] += gnd_iso # 0V
    iso_pwr[5] += drv[8] # VEE
    
    # Driver Logic
    drv[15] += vdd_3v3
    drv[9] += gnd
    drv[10] += mcu_pin_h
    drv[11] += mcu_pin_l
    drv[14] += vdd_3v3
    drv[3] += gnd_iso
    
    # Gate connections
    rg_h = R_0805(value="10")
    rg_l = R_0805(value="10")
    drv[4] += rg_h[1]; rg_h[2] += q_h[1]
    drv[6] += rg_l[1]; rg_l[2] += q_l[1]
    
    C_0805(value="100nF")([1, 2]) += (drv[5], gnd_iso)
    return drv

# Primary Drivers
add_driver_circuit(mcu[29], mcu[42], q1, q2, gnd_pri_l) # PA8, PB6
add_driver_circuit(mcu[30], mcu[45], q3, q4, gnd_pri_l) # PA9, PB8

# Secondary Drivers (simplified ground reference)
add_driver_circuit(mcu[31], mcu[46], q5, q6, gnd_sec_l) # PA10, PB9
add_driver_circuit(mcu[11], mcu[12], q7, q8, gnd_sec_l) # PA1, PA2

# Bulk Capacitors
C_film(value="1uF")([1, 2]) += (vin, gnd_pri_l)
C_film(value="1uF")([1, 2]) += (vout, gnd_sec_l)

ERC()
