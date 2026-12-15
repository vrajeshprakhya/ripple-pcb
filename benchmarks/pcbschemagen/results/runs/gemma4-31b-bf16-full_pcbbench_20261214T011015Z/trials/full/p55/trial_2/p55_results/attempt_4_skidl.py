from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND") 
vdd_3v3 = Net("VDD_3V3")

# Isolation Domains
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")
vdd_drv_pri = Net("VDD_DRV_PRI")
vee_drv_pri = Net("VEE_DRV_PRI")
vdd_drv_sec = Net("VDD_DRV_SEC")
vee_drv_sec = Net("VEE_DRV_SEC")

# External Interface Nets
can_txd_ext = Net("CAN_TXD")
can_rxd_ext = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Power Supply (Buck for MCU) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
u_buck[5] += NC 

# Input Decoupling for Buck
c_vin_dec = C_0805(value="10uF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd

# Boot Cap
c_boot = C_0805(value="100nF")
u_buck[6] += c_boot[1]
c_boot[2] += u_buck[2]

# LC Filter for Buck Output
l_out = L_0805(value="4.7uH")
u_buck[2] += l_out[1]
l_out[2] += vdd_3v3

c_out = C_0805(value="10uF")
vdd_3v3 += c_out[1]
c_out[2] += gnd

# Feedback loop
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vdd_3v3 += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48, 9] += vdd_3v3
mcu[23, 35, 47, 8] += gnd
mcu[44] += gnd 
mcu[7] += vdd_3v3 
mcu[1] += vdd_3v3 
# Mark unused MCU pins NC
mcu[2, 3, 4, 5, 6, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 32, 33, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46] += NC

# --- CAN Transceiver ---
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_3v3
can_trv[2] += gnd
can_trv[8] += gnd 
can_trv[1] += can_txd_ext 
can_trv[4] += can_rxd_ext 
can_trv[7] += can_h
can_trv[6] += can_l
can_trv[5] += NC 

# --- Current Sensing ---
ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += vdd_3v3
ina[2, 4] += gnd
ina[7, 3] += gnd 
# Shunt resistor directly between IN+ and IN-
r_shunt = R_0805(value="10m")
ina[8] += r_shunt[1]
r_shunt[2] += ina[1]
# Connect the shunt input to the power rail
r_shunt[1] += vin 
ina[5] += mcu[10] 

# --- Isolated Power for Drivers ---
iso_pri = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pri[1] += vdd_3v3 
iso_pri[2] += gnd
iso_pri[7] += vdd_drv_pri
iso_pri[6] += gnd_pri
iso_pri[5] += vee_drv_pri

iso_sec = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_sec[1] += vdd_3v3
iso_sec[2] += gnd
iso_sec[7] += vdd_drv_sec
iso_sec[6] += gnd_sec
iso_sec[5] += vee_drv_sec

# --- DAB Power Stage ---
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q5 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q6 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q7 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q8 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
xfmr[1, 2, 3] += vin
xfmr[4, 5, 6] += Net("PRI_MID")
xfmr[7, 8, 9] += vout
xfmr[10, 11, 12] += Net("SEC_MID")

l_leak = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_leak[1, 2, 3, 4, 5, 6] += Net("PRI_MID")
l_leak[7, 8, 9, 10, 11, 12] += Net("PRI_SENSE")

q1[2] += vin
q1[3] += Net("PRI_SENSE")
q2[2] += vin
q2[3] += Net("PRI_SENSE")
q3[2] += Net("PRI_SENSE")
q3[3] += gnd_pri
q4[2] += Net("PRI_SENSE")
q4[3] += gnd_pri

q5[2] += vout
q5[3] += Net("SEC_SENSE")
q6[2] += vout
q6[3] += Net("SEC_SENSE")
q7[2] += Net("SEC_SENSE")
q7[3] += gnd_sec
q8[2] += Net("SEC_SENSE")
q8[3] += gnd_sec

# --- Gate Drivers ---
def setup_driver(mcu_pin_h, mcu_pin_l, q_h, q_l, vdd_iso, gnd_iso, vee_iso):
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vdd_3v3
    drv[9] += gnd
    drv[5] += vdd_iso
    drv[3] += gnd_iso
    drv[8] += vee_iso
    drv[10] += mcu_pin_h
    drv[11] += mcu_pin_l
    
    rg_h = R_0805(value="10")
    drv[4] += rg_h[1]
    rg_h[2] += q_h[1]
    
    rg_l = R_0805(value="10")
    drv[6] += rg_l[1]
    rg_l[2] += q_l[1]
    
    drv[1, 2, 7, 12, 13, 14, 16] += NC
    return drv

drv1 = setup_driver(mcu[29], mcu[30], q1, q3, vdd_drv_pri, gnd_pri, vee_drv_pri)
drv2 = setup_driver(mcu[31], mcu[11], q2, q4, vdd_drv_pri, gnd_pri, vee_drv_pri)
drv3 = setup_driver(mcu[45], mcu[46], q5, q7, vdd_drv_sec, gnd_sec, vee_drv_sec)
drv4 = setup_driver(mcu[42], mcu[43], q6, q8, vdd_drv_sec, gnd_sec, vee_drv_sec)

# Decoupling
c_mcu = C_0805(value="100nF")
c_mcu[1] += vdd_3v3
c_mcu[2] += gnd

c_pri = C_0805(value="100nF")
c_pri[1] += vdd_drv_pri
c_pri[2] += gnd_pri

c_sec = C_0805(value="100nF")
c_sec[1] += vdd_drv_sec
c_sec[2] += gnd_sec

ERC()
