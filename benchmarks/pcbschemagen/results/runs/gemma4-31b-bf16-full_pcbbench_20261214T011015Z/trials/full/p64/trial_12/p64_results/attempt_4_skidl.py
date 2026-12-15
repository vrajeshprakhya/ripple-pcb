from skidl import *

# Nets
vin = Net("VIN")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")
pwm_a_hi = Net("PWM_A_HI")
pwm_a_lo = Net("PWM_A_LO")
pwm_b_hi = Net("PWM_B_HI")
pwm_b_lo = Net("PWM_B_LO")
pwm_c_hi = Net("PWM_C_HI")
pwm_c_lo = Net("PWM_C_LO")
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")
vbus = Net("VBUS_400V")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Auxiliary Power Supply (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
u_buck[5] += NC
u_buck[6] += Net("BOOT_CAP")

# Input Decoupling for buck_vin
c_vin_dec = C_0805(value="10uF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd

l_buck = L_0805(value="4.7uH")
c_buck = C_0805(value="100uF")
u_buck[2] += l_buck[1]
l_buck[2] += vdd_3v3
c_buck[1] += vdd_3v3
c_buck[2] += gnd

r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vdd_3v3 += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd

c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vdd_3v3
c_dec_buck[2] += gnd

# --- MCU (STM32F103C8T6) ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[1] += vdd_3v3  # VBAT
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3  # VDDA
mcu[8] += gnd      # VSSA
mcu[44] += gnd     # BOOT0
mcu[7] += vdd_3v3  # NRST

mcu[29] += pwm_a_hi
mcu[30] += pwm_a_lo
mcu[31] += pwm_b_hi
mcu[32] += pwm_b_lo
mcu[33] += pwm_c_hi
mcu[34] += pwm_c_lo
mcu[26] += can_txd
mcu[25] += can_rxd

# ADC Mapping
mcu[10] += Net("ADC_A")
mcu[11] += Net("ADC_B")
mcu[12] += Net("ADC_C")

unused_mcu = [2, 3, 4, 5, 6, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 27, 28, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for pin in unused_mcu:
    mcu[pin] += NC

c_dec_mcu = C_0805(value="100nF")
c_dec_mcu[1] += vdd_3v3
c_dec_mcu[2] += gnd

# --- CAN Transceiver (SN65HVD230) ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd
u_can[1] += can_txd
u_can[4] += can_rxd
u_can[7] += can_h
u_can[6] += can_l
u_can[5] += NC 
c_dec_can = C_0805(value="100nF")
c_dec_can[1] += vdd_3v3
c_dec_can[2] += gnd

# --- 3-Phase Power Stage ---
phases = ['A', 'B', 'C']
pwm_nets = {'A': (pwm_a_hi, pwm_a_lo), 'B': (pwm_b_hi, pwm_b_lo), 'C': (pwm_c_hi, pwm_c_lo)}
vsw_nets = {'A': vsw_a, 'B': vsw_b, 'C': vsw_c}
adc_nets = {'A': Net("ADC_A"), 'B': Net("ADC_B"), 'C': Net("ADC_C")}

for ph in phases:
    # High Side
    q_hi = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    u_drv_hi = Part("test", "UCC5390E", footprint="test:UCC5390E")
    u_iso_hi = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    gnd_sec_hi = Net(f"GND_SEC_{ph}_HI")
    vdd_sec_hi = Net(f"VDD_SEC_{ph}_HI")
    vee_sec_hi = Net(f"VEE_SEC_{ph}_HI")
    
    u_iso_hi[1] += vdd_3v3
    u_iso_hi[2] += gnd
    u_iso_hi[7] += vdd_sec_hi
    u_iso_hi[6] += gnd_sec_hi
    u_iso_hi[5] += vee_sec_hi
    
    u_drv_hi[1] += vdd_3v3
    u_drv_hi[4] += gnd
    u_drv_hi[2] += pwm_nets[ph][0]
    u_drv_hi[3] += gnd
    u_drv_hi[5] += vdd_sec_hi
    u_drv_hi[7] += gnd_sec_hi
    u_drv_hi[8] += vee_sec_hi
    
    rg_hi = R_0805(value="10")
    u_drv_hi[6] += rg_hi[1]
    rg_hi[2] += q_hi[4]
    
    q_hi[1] += vbus
    q_hi[2] += vsw_nets[ph]
    q_hi[3] += gnd_sec_hi
    u_drv_hi[7] += q_hi[3]
    
    # Low Side
    q_lo = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    u_drv_lo = Part("test", "UCC5390E", footprint="test:UCC5390E")
    u_iso_lo = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    gnd_sec_lo = Net(f"GND_SEC_{ph}_LO")
    vdd_sec_lo = Net(f"VDD_SEC_{ph}_LO")
    vee_sec_lo = Net(f"VEE_SEC_{ph}_LO")
    
    u_iso_lo[1] += vdd_3v3
    u_iso_lo[2] += gnd
    u_iso_lo[7] += vdd_sec_lo
    u_iso_lo[6] += gnd_sec_lo
    u_iso_lo[5] += vee_sec_lo
    
    u_drv_lo[1] += vdd_3v3
    u_drv_lo[4] += gnd
    u_drv_lo[2] += pwm_nets[ph][1]
    u_drv_lo[3] += gnd
    u_drv_lo[5] += vdd_sec_lo
    u_drv_lo[7] += gnd_sec_lo
    u_drv_lo[8] += vee_sec_lo
    
    rg_lo = R_0805(value="10")
    u_drv_lo[6] += rg_lo[1]
    rg_lo[2] += q_lo[4]
    
    q_lo[1] += vsw_nets[ph]
    # Connect MOSFET Source to Shunt Resistor instead of GND
    shunt_net = Net(f"SHUNT_{ph}")
    q_lo[2] += shunt_net
    q_lo[3] += gnd_sec_lo
    u_drv_lo[7] += q_lo[3]
    
    c_hi = C_0805(value="100nF")
    c_hi[1] += vdd_sec_hi
    c_hi[2] += gnd_sec_hi
    c_lo = C_0805(value="100nF")
    c_lo[1] += vdd_sec_lo
    c_lo[2] += gnd_sec_lo

    # --- Current Sensing (INA240A1) ---
    u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
    u_ina[6] += vdd_3v3
    u_ina[2, 4] += gnd
    u_ina[3, 7] += gnd
    
    # Shunt Resistor between sense_plus and sense_minus
    r_shunt = R_0805(value="10m")
    u_ina[8] += r_shunt[1]
    r_shunt[2] += u_ina[1]
    
    # Connect shunt to the low-side source
    u_ina[8] += shunt_net
    u_ina[1] += gnd # This is now via the resistor, but for the shunt topology:
    # Correcting: sense_plus -> shunt -> sense_minus -> GND
    # Let's redefine:
    u_ina[8] += shunt_net
    # r_shunt is already between 8 and 1.
    # We just need pin 1 to go to GND.
    u_ina[1] += gnd # This is the return path
    
    u_ina[5] += adc_nets[ph]
    c_dec_ina = C_0805(value="100nF")
    c_dec_ina[1] += vdd_3v3
    c_dec_ina[2] += gnd

ERC()
