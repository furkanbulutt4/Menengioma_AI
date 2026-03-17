import gdown
import nibabel as nib
import numpy as np
import matplotlib.pyplot as plt
import os

print("🚀 3 Boyutlu MR Çıkarma Sistemi Başlatılıyor...")

file_id = '1wXL1DzVhddbbmS4lJ8KVrBCBnX2lralW'
download_url = f'https://drive.google.com/uc?id={file_id}'
output_nii = 'temp_mri.nii.gz'
output_folder = 'mr_dilimleri' # Tüm resimlerin kaydedileceği klasör

# Eğer klasör yoksa oluştur
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

print("1. Google Drive'dan 3 Boyutlu MR dosyası indiriliyor (Eğer zaten varsa hızlı geçer)...")
if not os.path.exists(output_nii):
    gdown.download(download_url, output_nii, quiet=False)

print("2. Tıbbi görüntü okunuyor...")
img = nib.load(output_nii)
data = img.get_fdata()

# Toplam dilim sayısını (Z ekseni) buluyoruz
toplam_dilim = data.shape[2]
print(f"   -> MR'ın 3D Boyutları: {data.shape}")
print(f"   -> Bu beynin içinde tam {toplam_dilim} adet katman (dilim) var!")

print(f"3. Tüm dilimler kesilip '{output_folder}' klasörüne JPEG olarak kaydediliyor. Lütfen bekleyin...")

# BÜTÜN DİLİMLERİ DÖNGÜYLE KESİYORUZ
for i in range(toplam_dilim):
    slice_2d = data[:, :, i]
    slice_2d = np.rot90(slice_2d) # Düzeltme
    
    # Her bir dilimi numaralandırarak kaydet (Örn: dilim_0.jpg, dilim_1.jpg ...)
    dosya_adi = os.path.join(output_folder, f"dilim_{i}.jpg")
    plt.imsave(dosya_adi, slice_2d, cmap='gray')

# Temizlik
if os.path.exists(output_nii):
    os.remove(output_nii)

print(f"🎉 İŞLEM TAMAM! Tam {toplam_dilim} adet MR dilimi '{output_folder}' klasörüne başarıyla çıkarıldı.")