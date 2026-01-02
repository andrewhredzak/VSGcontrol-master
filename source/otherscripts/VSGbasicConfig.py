# created by Andrew Hredzak 
# rename to VSGcontrol 

import pyvisa  
#RS SMW IP: 192.168.1.99

instrument_address = 'TCPIP::192.168.1.99::inst0::INSTR'
vec_rootfile = "/var/user/"
# default set to /var/user/
# /var/user/     waveform root file
vec_filename = "PTSG-DEMO/" + "PTSGinputADC_norm3.wv"     #waveform file name


def VSGinit():


    try:
        # pyvisa connect 
        rm = pyvisa.ResourceManager()
        vsg = rm.open_resource(instrument_address)
        idn = vsg.query('*IDN?') # Query instrument ID
        print('Connection confirmed!')
        print(f'Instrument ID: {idn.strip()}')

        # vsg.write(":SOURce1:BB:ARBitrary:SIGNal:TYPE AWGN")  ????????????
         # SOURce1:AWGN:BWIDth 600000     #AWGN on. dont need 
        fullpath =   vec_rootfile + vec_filename      # combine to pass into WAV select
        vsg.write(f":SOUR1:BB:ARB:WAV:SEL \"{fullpath}\"") # load wv file
        vsg.write(':SOUR1:FREQ:CW 1e3')    # GHz  set freq
        vsg.write(':SOUR1:POW:POW -40')   # dBm  set sig gen output power
        vsg.write('SOUR1:BB:FOFF 95E6')    # :SOURce1:BB:FOFFset 95e6  # IQ modulator LO: 95 MHz 
        # IQ mod BB gain??
        # IQ mod internal BB??
        vsg.write('SOUR1:IQ:STAT 1')       # SOURce1:IQ:STATe 1          # IQ modulator [complex mixer] on
        vsg.write(':SOURce1:BB:ARBitrary:STATe 1') # baseband on  SOURce1:BB:ARBitrary:STATe ON
        vsg.write('OUTP:STAT OFF')  # RF on off  
        
        # Close the connection

        vsg.close()
        
    except Exception as e:
        print(f'Error: {e}')


def BB_BWset():
    print("set BB BW")
    #can set individiual BW 
def Vectorset():
    print("load vector")
    
    # will load new vector for individual svg


if __name__ == "__main__":
    VSGinit()
