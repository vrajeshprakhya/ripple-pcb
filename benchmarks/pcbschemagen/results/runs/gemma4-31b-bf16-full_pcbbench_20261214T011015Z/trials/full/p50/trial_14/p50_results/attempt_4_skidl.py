from skidl import *

# Nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_3v3 = Net("VDD_3V3")

# Phase Outputs
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MCU
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47, 8] += gnd_pri
mcu[9] += vdd_3v3  # VDDA
mcu[44] += gnd_pri # BOOT0
mcu[7] += vdd_3v3  # NRST

# Mark all other MCU pins as NC
used_signals = {29, 30, 15, 18, 19, 21, 10, 11, 24, 36, 48, 23, 35, 47, 8, 9, 44, 7}
for p in range(1, 49):
    if p not in used_signals:
        mcu[p] += NC

# Current Sense Amplifiers
ina_a = Part("test", "INA240A1", footprint="test:INA240A1")
ina_b = Part("test", "INA240A1", footprint="test:INA240A1")

for ina in [ina_a, ina_b]:
    ina[6] += vdd_3v3
    ina[2, 4] += gnd_pri
    ina[3, 7] += gnd_pri # REF pins to GND
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_3v3
    c_dec[2] += gnd_pri

mcu[10] += ina_a[5] # PA0 <- Out A
mcu[11] += ina_b[5] # PA1 <- Out B

# Half-Bridge Helper Function
def create_half_bridge(phase_name, pwm_hi, pwm_lo, v_out_net, sense_ina=None):
    gnd_sec_hi = Net(f"GND_SEC_{phase_name}_HI")
    gnd_sec_lo = Net(f"GND_SEC_{phase_name}_LO")
    vdd_sec_hi = Net(f"VDD_SEC_{phase_name}_HI")
    vee_sec_hi = Net(f"VEE_SEC_{phase_name}_HI")
    vdd_sec_lo = Net(f"VDD_SEC_{phase_name}_LO")
    vee_sec_lo = Net(f"VEE_SEC_{phase_name}_LO")

    q_hi = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q_lo = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

    q_hi[1] += vin
    q_hi[2] += v_out_net
    q_hi[3] += gnd_sec_hi

    # Low side source connection
    q_lo[1] += v_out_net
    
    # Handle Shunt Resistor for current sensing
    if sense_ina:
        shunt = R_0805(value="10m")
        q_lo[2] += shunt[1]
        shunt[2] += gnd_pri
        # Connect INA240A1 to shunt
        sense_ina[8] += shunt[1] # IN+ to MOSFET Source
        sense_ina[1] += gnd_pri   # IN- to GND
        # The Kelvin source for the driver still needs to be connected
        # In a real board, the driver GND2 connects to the MOSFET Source (Pin 2)
        q_lo[3] += shunt[1] 
    else:
        q_lo[2] += gnd_pri
        q_lo[3] += gnd_pri
        # Create a local GND_SEC_LO for the driver to satisfy isolation rules
        # In a non-sensed low side, GND_SEC_LO is effectively GND_PRI
        gnd_sec_lo += gnd_pri

    drv_hi = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_lo = Part("test", "UCC5390E", footprint="test:UCC5390E")

    for drv in [drv_hi, drv_lo]:
        drv[1] += vdd_3v3
        drv[4] += gnd_pri
        C_0805(value="100nF")[1] += vdd_3v3
        C_0805(value="100nF")[2] += gnd_pri

    drv_hi[2] += pwm_hi
    drv_hi[3] += gnd_pri
    drv_lo[2] += pwm_lo
    drv_lo[3] += gnd_pri

    drv_hi[5] += vdd_sec_hi
    drv_hi[7] += gnd_sec_hi
    drv_hi[8] += vee_sec_hi
    drv_lo[5] += vdd_sec_lo
    drv_lo[7] += gnd_sec_lo
    drv_lo[8] += vee_sec_lo

    rg_hi = R_0805(value="10")
    rg_lo = R_0805(value="10")
    drv_hi[6] += rg_hi[1]; rg_hi[2] += q_hi[4]
    drv_lo[6] += rg_lo[1]; rg_lo[2] += q_lo[4]

    iso_hi = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_lo = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")

    for iso in [iso_hi, iso_lo]:
        iso[1] += vdd_3v3
        iso[2] += gnd_pri

    iso_hi[7] += vdd_sec_hi
    iso_hi[6] += gnd_sec_hi
    iso_hi[5] += vee_sec_hi
    iso_lo[7] += vdd_sec_lo
    iso_lo[6] += gnd_sec_lo
    iso_lo[5] += vee_sec_lo

    # Secondary Decoupling Capacitors
    C_0805(value="100nF")[1] += vdd_sec_hi
    C_0805(value="100nF")[2] += gnd_sec_hi
    C_0805(value="100nF")[1] += vdd_sec_lo
    C_0805(value="100nF")[2] += gnd_sec_lo

# Instantiate 3 phases
create_half_bridge("A", mcu[29], mcu[18], vsw_a, sense_ina=ina_a)
create_half_bridge("B", mcu[30], mcu[19], vsw_b, sense_ina=ina_b)
create_half_bridge("C", mcu[15], mcu[21], vsw_c)

ERC()
