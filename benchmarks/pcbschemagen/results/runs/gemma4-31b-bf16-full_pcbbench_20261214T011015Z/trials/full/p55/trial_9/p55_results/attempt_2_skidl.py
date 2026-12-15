from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

vdd_3v3 = Net("VDD_3V3")

# External Interface Nets
can_txd_ext = Net("CAN_TXD")
can_rxd_ext = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[8] += gnd # VSSA
mcu[9] += vdd_3v3 # VDDA
mcu[44] += gnd # BOOT0
mcu[7] += vdd_3v3 # NRST pullup

# Mark unused MCU pins as NC
mcu[1, 2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 31, 34, 37, 38, 39, 40, 41, 45, 46] += NC

# --- CAN Transceiver ---
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_3v3
can_trv[2] += gnd
can_trv[8] += gnd # High speed
can_trv[1] += can_txd_ext # Input from external TXD
can_trv[4] += can_rxd_ext # Output to external RXD
can_trv[7] += can_h
can_trv[6] += can_l
can_trv[5] += NC # VREF

# --- Current Sense ---
ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += vdd_3v3
ina[2, 4] += gnd
ina[7, 3] += gnd # REF1, REF2
ina[8] += vin # Sense +
r_shunt = R_0805(value="10m")
r_shunt[1] += ina[1]
r_shunt[2] += gnd_pri
ina[5] += mcu[10] # PA0 ADC_IN0

# --- DAB Primary Bridge ---
q_pri = [Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H") for _ in range(4)]
# Leg 1
q_pri[0][2] += vin
q_pri[0][3] += q_pri[1][2]
q_pri[1][3] += gnd_pri
# Leg 2
q_pri[2][2] += vin
q_pri[2][3] += q_pri[3][2]
q_pri[3][3] += gnd_pri

# --- DAB Secondary Bridge ---
q_sec = [Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H") for _ in range(4)]
# Leg 1
q_sec[0][2] += vout
q_sec[0][3] += q_sec[1][2]
q_sec[1][3] += gnd_sec
# Leg 2
q_sec[2][2] += vout
q_sec[2][3] += q_sec[3][2]
q_sec[3][3] += gnd_sec

# --- Transformer ---
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
xfmr[1,2,3] += q_pri[0][3] # Primary 1 to Leg 1 mid
xfmr[4,5,6] += q_pri[2][3] # Primary 2 to Leg 2 mid
xfmr[7,8,9] += q_sec[0][3] # Secondary 1 to Leg 1 mid
xfmr[10,11,12] += q_sec[2][3] # Secondary 2 to Leg 2 mid

# --- Gate Drivers & Isolated Power ---
# We need 4 drivers total (2 primary, 2 secondary)
all_drivers = []
all_iso_pwr = []

# Primary Drivers
for i in range(2):
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    
    iso[1] += vdd_3v3
    iso[2] += gnd
    iso[7] += drv[5] # VDD
    iso[6] += drv[3] # COM
    iso[5] += drv[8] # VEE
    
    drv[15] += vdd_3v3
    drv[9] += gnd
    drv[14] += vdd_3v3 # Enable
    drv[10] += mcu[29 if i==0 else 30] # PWM PA8, PA9
    
    # Gate Resistors
    rg_h, rg_l = R_0805(value="10"), R_0805(value="10")
    drv[4] += rg_h[1]; rg_h[2] += q_pri[i*2][1]
    drv[6] += rg_l[1]; rg_l[2] += q_pri[i*2+1][1]
    
    # Mark unused driver pins NC
    drv[1, 2, 7, 11, 12, 13, 16] += NC
    
    all_drivers.append(drv)
    all_iso_pwr.append(iso)

# Secondary Drivers
for i in range(2):
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    
    iso[1] += vdd_3v3
    iso[2] += gnd
    iso[7] += drv[5]
    iso[6] += drv[3]
    iso[5] += drv[8]
    
    drv[15] += vdd_3v3
    drv[9] += gnd
    drv[14] += vdd_3v3
    drv[10] += mcu[42 if i==0 else 43] # PWM PB6, PB7
    
    rg_h, rg_l = R_0805(value="10"), R_0805(value="10")
    drv[4] += rg_h[1]; rg_h[2] += q_sec[i*2][1]
    drv[6] += rg_l[1]; rg_l[2] += q_sec[i*2+1][1]
    
    drv[1, 2, 7, 11, 12, 13, 16] += NC
    
    all_drivers.append(drv)
    all_iso_pwr.append(iso)

# --- Decoupling and Bulk ---
c_vin = C_film(value="1uF")
c_vin[1] += vin
c_vin[2] += gnd_pri

c_vout = C_film(value="1uF")
c_vout[1] += vout
c_vout[2] += gnd_sec

for d in all_drivers:
    cd = C_0805(value="100nF")
    cd[1] += d[5]
    cd[2] += d[3]

ERC()
