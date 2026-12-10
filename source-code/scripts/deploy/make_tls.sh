#!/usr/bin/env bash
# Makes a private certificate authority and one server certificate each for PostgreSQL and Redis (names: postgres, redis) in ./certs.
# Use it for the first production-profile run on one server. With a company authority or a cloud database, skip this script and
# put your own ca.pem, postgres.pem/postgres.key and redis.pem/redis.key in ./certs instead. The certs folder is ignored by version control.
# Run from source-code/:  bash scripts/deploy/make_tls.sh
set -euo pipefail
export MSYS_NO_PATHCONV=1   # keeps "/CN=..." intact when run from Git Bash on Windows
DIR="${1:-certs}"; DAYS="${TLS_DAYS:-825}"
mkdir -p "$DIR"; cd "$DIR"
[ -f ca.key ] || { openssl genrsa -out ca.key 4096 2>/dev/null; openssl req -x509 -new -key ca.key -sha256 -days "$DAYS" -subj "/CN=FDAPI private CA" -out ca.pem; }
for name in postgres redis; do
  openssl genrsa -out "$name.key" 3072 2>/dev/null
  openssl req -new -key "$name.key" -subj "/CN=$name" -out "$name.csr"
  printf "subjectAltName=DNS:%s\nextendedKeyUsage=serverAuth\n" "$name" > "$name.ext"
  openssl x509 -req -in "$name.csr" -CA ca.pem -CAkey ca.key -CAcreateserial -days "$DAYS" -sha256 -extfile "$name.ext" -out "$name.pem" 2>/dev/null
  rm -f "$name.csr" "$name.ext"
done
chmod 644 ca.pem postgres.pem redis.pem; chmod 600 ca.key
chmod 644 postgres.key redis.key   # read by the container user; the folder itself must be readable only by the operator
echo "Certificates written to $PWD (valid $DAYS days). Keep ca.key off the server after use."
