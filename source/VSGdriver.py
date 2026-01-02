import pyvisa


class VSGhandler:
    # object to init and send some commands to talk to SMW200A 
    def __init__(self, rm, scpi_address):
        print(f"scpi addres init: {scpi_address}")
        # Demo base config
        try:
            self.vsg = rm.open_resource(scpi_address)
            idn = self.vsg.query('*IDN?')              # print instrument info
            print(f"Connected to: {idn.strip()}")

            self.vsg.write(':SOUR1:FREQ:CW 1.11e9')         # GHz  set freq
            self.vsg.write(':SOUR1:POW:POW -40')            # dBm  set sig gen output power
            self.vsg.write('SOUR1:BB:FOFF 95E6')            #  IQ modulator LO: 95 MHz 
            # IQ mod BB gain??
            # IQ mod internal BB??
            self.vsg.write('SOUR1:IQ:STAT 1')               # IQ modulator [complex mixer] on
            self.vsg.write(':SOURce1:BB:ARBitrary:STATe 1') # baseband on  SOURce1:BB:ARBitrary:STATe ON
            self.vsg.write('OUTP:STAT OFF')                 # RF on off  
        except Exception as e:
            print(f"Error connecting to instrument: {e}")
            raise
         
    
    def close(self):
        if self.instrument:
            self.instrument.close()
            print("connection closed")  


    #def load vector file 
    def load_vector_file(self,vpath,vfile):
        print(f"in load vector. path:{vpath} ")
        print(f"in load vector. file:{vfile} ")
        self.vsg.write(f":SOUR1:BB:ARB:WAV:SEL \"{vpath+vfile}\"") # load wv file
        
    #def change RF freq
    def setRFfreq(self,RFfreq):
        print(f"new freq set: {RFfreq}")
        self.vsg.write(f':SOUR1:FREQ:CW {RFfreq}')    # GHz  set freq


    #def chnage BB freq
    def setBBoffset(self,BBfreq):
        self.vsg.write(f'SOUR1:BB:FOFF {BBfreq}')    # IQ modulator LO baseband offset freq


     