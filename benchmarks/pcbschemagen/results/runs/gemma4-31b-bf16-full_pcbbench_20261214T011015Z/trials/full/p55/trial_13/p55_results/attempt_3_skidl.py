from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")

# External Interface Nets
can_txd_ext = Net("CAN_TXD")
can_rxd_ext = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# Isolated Power Rails
vdd_drv_pri = Net("VDD_DRV_PRI")
gnd_drv_pri = Net("GND_DRV_PRI")
vee_drv_pri = Net("VEE_DRV_PRI")

vdd_drv_sec = Net("VDD_DRV_SEC")
gnd_drv_sec = Net("GND_DRV_SEC")
vee_drv_sec = Net("VEE_DRV_SEC")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3 # VDDA
mcu[8] += gnd     # VSSA
mcu[44] += gnd    # BOOT0
mcu[7] += vdd_3v3 # NRST
mcu[1] += NC      # VBAT
mcu[2, 3, 4, 5, 6] += NC
mcu[11, 12, 13, 14, 15, 16, 17, 18, 19, 20] += NC
mcu[21, 22] += NC
mcu[27, 28] += NC
mcu[39, 40, 41, 42, 43, 45, 46] += NC

# --- CAN Transceiver ---
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_3v3
can_trv[2] += gnd
can_trv[8] += gnd
can_trv[1] += mcu[26] # MCU CAN_TX
can_trv[4] += mcu[25] # MCU CAN_RX
can_trv[7] += can_h
can_trv[6] += can_l
can_trv[5] += NC      # VREF

# Connect to external interface nets
can_txd_ext += can_trv[1]
can_rxd_ext += can_trv[4]

# --- Buck Regulator ---
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vin
buck[1] += gnd
buck[5] += NC
# Boot cap
c_boot = C_0805(value="100nF")
c_boot[1] += buck[6]
c_boot[2] += buck[2]
# Feedback
rfb1 = R_0805(value="100k")
rfb2 = R_0805(value="10k")
buck[4] += rfb1[1]
rfb1[2] += rfb2[1]
rfb2[2] += gnd
# Output
l_buck = Part("test", "L", footprint="test:L_0805", value="10uH")
buck[2] += l_buck[1]
l_buck[2] += vdd_3v3
c_out = C_0805(value="10uF")
vdd_3v3 += c_out[1]
c_out[2] += gnd

# --- Current Sense ---
ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += vdd_3v3
ina[2, 4] += gnd
ina[7, 3] += gnd
ina[5] += mcu[10] # ADC PA0
r_shunt = R_0805(value="10m")
vin += r_shunt[1]
r_shunt[2] += ina[8]
ina[1] += Net("PRI_BRIDGE_SENSE")

# --- Isolated Power ---
iso_pri = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pri[1] += vdd_3v3
iso_pri[2] += gnd
iso_pri[7] += vdd_drv_pri
iso_pri[6] += gnd_drv_pri
iso_pri[5] += vee_drv_pri

iso_sec = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_sec[1] += vdd_3v3
iso_sec[2] += gnd
iso_sec[7] += vdd_drv_sec
iso_sec[6] += gnd_drv_sec
iso_sec[5] += vee_drv_sec

# --- Gate Driver Helper ---
def create_half_bridge(q_high, q_low, vdd, vee, gnd_iso, pwm_h, pwm_l):
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vdd_3v3
    drv[9] += gnd
    drv[5] += vdd
    drv[8] += vee
    drv[3] += gnd_iso
    drv[14] += vdd_3v3
    drv[10] += pwm_h
    drv[11] += pwm_l
    # NC pins
    drv[1, 2, 7, 12, 13, 16] += NC
    
    rg_h = R_0805(value="10")
    rg_l = R_0805(value="10")
    drv[4] += rg_h[1]
    rg_h[2] += q_high[1]
    drv[6] += rg_l[1]
    rg_l[2] += q_low[1]
    
    q_high[3] += gnd_iso
    q_low[3] += gnd_iso
    return drv

# --- Primary Bridge ---
q1p = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2p = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q3p = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q4p = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q1p[2] += vin
q2p[2] += vin
q1p[3] += Net("PRI_NODE_A")
q2p[3] += Net("PRI_NODE_B")
q3p[2] += Net("PRI_NODE_A")
q4p[2] += Net("PRI_NODE_B")
q3p[3] += gnd_drv_pri
q4p[3] += gnd_drv_pri

create_half_bridge(q1p, q3p, vdd_drv_pri, vee_drv_pri, gnd_drv_pri, mcu[29], mcu[30])
create_half_bridge(q2p, q4p, vdd_drv_pri, vee_drv_pri, gnd_drv_pri, mcu[31], mcu[32])

# --- Power Stage (L + Xfmr) ---
l_leak = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_leak[1,2,3,4,5,6] += Net("PRI_BRIDGE_SENSE")
l_leak[7,8,9,10,11,12] += Net("PRI_XFMR_IN")

xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
xfmr[1,2,3] += Net("PRI_XFMR_IN")
xfmr[4,5,6] += Net("PRI_NODE_B")

# --- Secondary Bridge ---
q1s = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2s = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q3s = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q4s = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

xfmr[7,8,9] += q1s[2]
xfmr[10,11,12] += q2s[2]

q1s[3] += Net("SEC_NODE_A")
q2s[3] += Net("SEC_NODE_B")
q3s[2] += Net("SEC_NODE_A")
q4s[2] += Net("SEC_NODE_B")
q3s[3] += gnd_drv_sec
q4s[3] += gnd_drv_sec

create_half_bridge(q1s, q3s, vdd_drv_sec, vee_drv_sec, gnd_drv_sec, mcu[33], mcu[34])
create_half_bridge(q2s, q4s, vdd_drv_sec, vee_drv_sec, gnd_drv_sec, mcu[37], mcu[38])

# Output connection
vout += Net("SEC_NODE_A")

# Decoupling
C_0805_dec = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c_mcu = C_0805_dec(value="100nF")
c_mcu[1] += vdd_3v3
c_mcu[2] += gnd

c_can = C_0805_dec(value="100nF")
c_can[1] += vdd_3v3
c_can[2] += gnd

ERC()
