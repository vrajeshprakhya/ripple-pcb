from skidl import *

TXD = Net("TXD")
RXD = Net("RXD")
CANH = Net("CANH")
CANL = Net("CANL")
VCC = Net("VCC")
GND = Net("GND")

u1 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u1[1] += TXD
u1[2] += GND
u1[3] += VCC
u1[4] += RXD
u1[5] += NC
u1[6] += CANL
u1[7] += CANH
u1[8] += GND

R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_term = R_0805(value="120")
r_term[1] += CANH
r_term[2] += CANL

C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c_dec = C_0805(value="100nF")
c_dec[1] += VCC
c_dec[2] += GND

ERC()
