# Python 3.12 tabanlı bir imaj kullanıyoruz
FROM python:3.12-slim

# Sistem bağımlılıklarını yükleyelim (dlib için gerekli araçlar)
RUN apt-get update && \
    apt-get install -y \
    build-essential \
    cmake \
    g++ \
    wget \
    libboost-all-dev \
    libeigen3-dev \
    libopencv-dev \
    libopenblas-dev \
    && rm -rf /var/lib/apt/lists/*

# dlib ve diğer Python kütüphanelerini yükleyelim
RUN pip install --upgrade pip
RUN pip install dlib

# Çalışma dizini ayarla
WORKDIR /app

# Uygulamanızın dosyalarını Docker konteynırına kopyalayın
COPY . /app

# Uygulamanızı başlatacak komutu belirleyin (gerekirse)
CMD ["python", "your_script.py"]
