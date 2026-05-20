import cv2

# Yüz algılama için Haar Cascade sınıflandırıcısını yükle
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Ünlülerin resim dosyaları ve isimleri
celebrities = {
    'Angelina Jolie': 'C:/Users/Zeynep Akdemir/Desktop/face_recognition_project/celebrities/Angelina_Jolie.jpg',
    'Bill Gates': 'C:/Users/Zeynep Akdemir/Desktop/face_recognition_project/celebrities/Bill_Gates.jpg',
    'Demi Lovato': 'C:/Users/Zeynep Akdemir/Desktop/face_recognition_project/celebrities/Demi_Lovato.jpg',
    'Elon Musk': 'C:/Users/Zeynep Akdemir/Desktop/face_recognition_project/celebrities/Elon_Musk.jpg',
    'Emma Watson': 'C:/Users/Zeynep Akdemir/Desktop/face_recognition_project/celebrities/Emma_Watson.jpg',
    'Jennifer Aniston': 'C:/Users/Zeynep Akdemir/Desktop/face_recognition_project/celebrities/Jennifer_Aniston.jpg',
    'Johnny Depp': 'C:/Users/Zeynep Akdemir/Desktop/face_recognition_project/celebrities/Johnny_Depp.jpg',
    'Olivia Rodrigo': 'C:/Users/Zeynep Akdemir/Desktop/face_recognition_project/celebrities/Olivia_Rodrigo.jpg',
    'Tim Burton': 'C:/Users/Zeynep Akdemir/Desktop/face_recognition_project/celebrities/Tim_Burton.jpg'
}

# Önceki pencere adını tut
previous_window_name = None

# Her ünlü için yüz algıla
for name, image_path in celebrities.items():
    # Görüntüyü yükle
    image = cv2.imread(image_path)
    
    # Görüntüyü gri tonlamaya çevir
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Yüzleri algıla
    faces = face_cascade.detectMultiScale(gray_image, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

    # En iyi yüzü tutmak için değişken
    best_face = None
    best_area = 0  # Yüz alanı

    # Her yüzü kontrol et
    for (x, y, width, height) in faces:
        # Yüzün boyutunu kontrol et (örneğin, 50x50 pikselden küçükse atla)
        if width > 50 and height > 50:
            area = width * height
            # Eğer bu yüz, daha önce bulunan en büyük yüzse, güncelle
            if area > best_area:
                best_area = area
                best_face = (x, y, width, height)

    # Eğer en iyi yüz bulunduysa kutu çiz
    if best_face:
        x, y, width, height = best_face
        cv2.rectangle(image, (x, y), (x + width, y + height), (0, 0, 0), 2)  # Siyah kutu
        cv2.putText(image, name, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

    # Önceki pencereyi kapat
    if previous_window_name:
        cv2.destroyWindow(previous_window_name)

    # Yeni pencereyi göster
    cv2.imshow(f'Yüz Algılama - {name}', image)
    previous_window_name = f'Yüz Algılama - {name}'

    # Bir tuşa basılmasını bekle
    cv2.waitKey(0)

# Tüm pencereleri kapat
cv2.destroyAllWindows()
