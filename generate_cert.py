from OpenSSL import crypto

# Generate key
key = crypto.PKey()
key.generate_key(crypto.TYPE_RSA, 2048)

# Create certificate
cert = crypto.X509()
cert.get_subject().C = "IN"
cert.get_subject().ST = "Karnataka"
cert.get_subject().L = "Bangalore"
cert.get_subject().O = "AuctionServer"
cert.get_subject().OU = "CNProject"
cert.get_subject().CN = "localhost"

cert.set_serial_number(1000)
cert.gmtime_adj_notBefore(0)
cert.gmtime_adj_notAfter(365*24*60*60)

cert.set_issuer(cert.get_subject())
cert.set_pubkey(key)
cert.sign(key, 'sha256')

# Write certificate
with open("cert.pem", "wb") as f:
    f.write(crypto.dump_certificate(crypto.FILETYPE_PEM, cert))

# Write key
with open("key.pem", "wb") as f:
    f.write(crypto.dump_privatekey(crypto.FILETYPE_PEM, key))

print("SSL certificate generated successfully.")