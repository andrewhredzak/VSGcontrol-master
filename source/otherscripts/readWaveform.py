import RsWaveform
import pprint #pretty print


filename = "C:/PTSG_DEMO/VSGcontrol/vector/PTSGinputADC_norm3.wv"
wv = RsWaveform.RsWaveform(file=filename)

testdata = wv.data[0]
metadata = wv.meta[0]


#print("testdat: " ,testdata )
#print("metadata: ",metadata )

filename = "C:/PTSG_DEMO/VSGcontrol/output/ptsg_norm3.txt"
with open(filename, 'w') as f:
    pprint.pprint("#### meta data ####", stream=f)
    pprint.pprint(metadata, stream=f)
    for i, sample in enumerate(testdata):
        #f.write(f"{i}\t{sample.real:.10f}\t{sample.imag:.10f}\n")
        f.write("{}\t{:.10f}\t{:.10f}\n".format(i, sample.real, sample.imag))
    
print("done")