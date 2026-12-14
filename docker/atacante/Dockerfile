# Contenedor atacante para el laboratorio DKS (Kali rolling).
# Trae las herramientas de la clase. La primera construccion descarga
# bastante (~2-3 GB); hazla ANTES de clase.
FROM kalilinux/kali-rolling

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
      nmap \
      hydra \
      smbclient \
      samba-common-bin \
      enum4linux \
      snmp \
      snmp-mibs-downloader \
      redis-tools \
      default-mysql-client \
      ftp \
      netcat-traditional \
      seclists \
      iputils-ping \
      iproute2 \
      python3 \
    && rm -rf /var/lib/apt/lists/*

# Diccionario pequeno del laboratorio (ademas de /usr/share/wordlists de Kali)
WORKDIR /root
CMD ["/bin/bash"]
