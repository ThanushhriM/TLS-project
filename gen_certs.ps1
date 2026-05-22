New-Item -ItemType Directory -Force -Path certs | Out-Null
Set-Location certs

openssl genrsa -out ca.key 4096
openssl req -new -x509 -days 1826 -key ca.key -out ca.crt -subj "/CN=DevCA"

openssl genrsa -out server.key 2048
openssl req -new -key server.key -out server.csr -subj "/CN=localhost"
openssl x509 -req -days 365 -in server.csr -CA ca.crt -CAkey ca.key -CAcreateserial -out server.crt

openssl genrsa -out client.key 2048
openssl req -new -key client.key -out client.csr -subj "/CN=server-a"
openssl x509 -req -days 365 -in client.csr -CA ca.crt -CAkey ca.key -CAcreateserial -out client.crt

Write-Host "Done! Certs are in ./certs/" -ForegroundColor Green