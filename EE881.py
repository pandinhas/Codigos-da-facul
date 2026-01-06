import numpy as np
from pyldpc import make_ldpc, encode, decode, get_message

def txt_ascii(txt):
    bits = []
    b = ''.join(format(ord(char), '08b') for char in txt)
    for i in range(len(b)):
        bits.append(int(b[i]))
    return b, bits

def ascii_txt(b):
    chars = [b[i:i+8] for i in range(0, len(b), 8)]
    txt = ''.join(chr(int(char, 2)) for char in chars)
    return txt

txt = input("Digite a mensagem para ser enviada: ")

sigma = float(input("Digite o valor da variância do canal: "))

if len(txt) > 140:
   print("Mensagem muito longa, máximo de 140 caracteres.")
   exit()

b, bits = txt_ascii(txt)

n = 512
d_v = 2
d_c = 4
snr = 10*np.log10(1/sigma)

H, G = make_ldpc(n, d_v, d_c, systematic=True, sparse=True)
k = G.shape[1]

msg_decoded = []

if len(bits) % k == 0:

    for i in range(len(bits)//k):     
        msg = [bits[i*k:(i+1)*k]] 
        msg = np.asarray(msg)
        msg = msg.T         
        y = encode(G, msg, snr)
        d = decode(H, y, snr, maxiter=1000)
        x = get_message(G, d).tolist()
        msg_decoded.extend(x)



else:
        bits_extra = 0
        while(len(bits) % k != 0):
            bits.append(0)
            bits_extra += 1
        for i in range(len(bits)//k):     
            msg = [bits[i*k:(i+1)*k]] 
            msg = np.asarray(msg)
            msg = msg.T         
            y = encode(G, msg, snr)
            d = decode(H, y, snr, maxiter=1000)
            x = get_message(G, d).tolist()
            msg_decoded.extend(x)
        msg_decoded = msg_decoded[:-bits_extra]    


erros = 0
for i in range(0,len(msg_decoded),8):
    if msg_decoded[i:i+8] != bits[i:i+8]:
        erros += 1

msg_decoded = ''.join(str(bit) for bit in msg_decoded)
print("Número de caractéres com erro:", erros ,f'\n{ascii_txt(msg_decoded)}' )


