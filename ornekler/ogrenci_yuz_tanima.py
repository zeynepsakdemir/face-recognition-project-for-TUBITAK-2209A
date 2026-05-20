from deepface import DeepFace
import cv2
import os

# Tüm resim yollarını tarayan bir fonksiyon
def get_all_image_paths(directory):
    image_paths = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.lower().endswith(('.jpg', '.jpeg', '.png')):  # Görsel dosyaları filtrele
                image_paths.append(os.path.join(root, file))
    return image_paths

# Öğrencilerin fotoğraflarının olduğu ana dizin
students_dir = r"C:\Users\Zeynep Akdemir\Desktop\face_recognition_project\ornekler\students"
if os.path.exists(students_dir):
    print("Dizin içeriği:", os.listdir(students_dir))

# Tüm öğrenci resimlerini dizin altından tarayarak listele
all_image_paths = get_all_image_paths(students_dir)
print("Taranan Resim Yolları:")
for path in all_image_paths:
    print(path)

# Öğrenci bilgilerini içeren bir sözlük
students_info = {
    "zeynep_akdemir": ("Bilisim Sistemleri Muhendisligi", "2312102008"),
    "ahmet_sakdemir": ("Bilisim Sistemleri Muhendisligi", "2017000001"),
    "ali_demir": ("Yazilim Muhendisligi", "2017000002"),
    "ayse_tasoren": ("Grafik ve Tasarim", "2017000003"),
    "elif_yilmaz": ("Bilgisayar Programciligi", "2017000004"),
    "elvan_duman": ("Dr. Ogr. Uyesi, Yazilim Muhendisligi", "0000000000"),
    "mehmet_tuna": ("Grafik Tasarim", "231244567"),  # Yeni öğrenci
}

# Video kaynağını başlat (kamera)
video_capture = cv2.VideoCapture(0)

if not video_capture.isOpened():
    print("Kamera açılmadı! Lütfen kameranızı kontrol edin.")
    exit()

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

# DeepFace işlemi için tanımlanan bayrak
recognizing_face = False

while True:
    ret, frame = video_capture.read()
    if not ret:
        print("Kameradan görüntü alınamadı.")
        break

    # Gri tonlamaya çevir (DeepFace ile uyumlu)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Yüzleri tespit et
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

    # Eğer hiç yüz tespit edilmediyse, işlem yapma
    if len(faces) == 0:
        continue

    # İlk tespit edilen yüzü al
    (x, y, w, h) = faces[0]
    face_roi = frame[y:y + h, x:x + w]  # Yüz bölgesini al
    
    if not recognizing_face:  # Yüz tanıma yapılmadıysa
        try:
            # DeepFace ile tanıma
            result = DeepFace.find(face_roi, db_path=students_dir, model_name='VGG-Face', enforce_detection=False)
            print("DeepFace Sonucu:", result)

            if len(result) > 0:
                identity_path = result[0].iloc[0]["identity"]  # İlk satırdaki "identity" sütununu al
                recognized_name = os.path.basename(identity_path).split("\\")[-1].split(".")[0]

                print("Tanınan Kişi:", recognized_name)

                # Öğrenci bilgilerini getir
                for student_key, (department, student_id) in students_info.items():
                    if recognized_name.startswith(student_key):
                        cv2.putText(frame, f"{student_key.replace('_', ' ').title()}", (10, 30), 
                                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                        cv2.putText(frame, f"ID: {student_id}", (10, 70), 
                                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                        cv2.putText(frame, f"Bolum: {department}", (10, 110), 
                                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                        break
                else:
                    cv2.putText(frame, "GIRIS YAPILAMADI", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

            recognizing_face = True  # Yüz tanıma tamamlandı

        except Exception as e:
            print(f"Yüz tanıma hatası: {e}")
            cv2.putText(frame, "GIRIS YAPILAMADI", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    # Sonuçları ekranda göster
    cv2.imshow('Öğrenci Yüz Tanıma', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

    # Eğer yüz tanıma yapılmışsa, bir sonraki karede yüz tekrar tanınmasın
    if recognizing_face:
        recognizing_face = False

# Kaynakları serbest bırak
video_capture.release()
cv2.destroyAllWindows()
input("Çıkmak için Enter'a basın...")
