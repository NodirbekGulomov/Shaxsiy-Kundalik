**Loyiha nomi:** Shaxsiy Kundalik

Ushbu loyihada foydalanuvchi ro'yxatdan o'tishi, tizimga kirishi va faqat o'zining kundalik yozuvlarini boshqarishi kerak.

---

**Custom User**

`AbstractUser` dan foydalanib custom user modeli yarating.

**Kundalik modeli**

Quyidagi maydonlarga ega model yarating:

* Sarlavha  
* Matn  
* Kayfiyat (Xursand, Oddiy, Xafa)  
* Muhim (Ha / Yo'q)  
* Muallif  
* Yaratilgan sana

---

**Ro'yxatdan o'tish sahifasi**

Foydalanuvchidan quyidagi ma'lumotlar so'ralsin:

* Ism  
* Familiya  
* Username  
* Email  
* Parol  
* Parolni tasdiqlash

**Talablar:**

* Username takrorlanmasligi kerak.  
* Email takrorlanmasligi kerak.  
* Parol va parolni tasdiqlash bir xil bo'lishi kerak.  
* Barcha maydonlar to'ldirilishi shart.

Ro'yxatdan muvaffaqiyatli o'tgandan so'ng foydalanuvchi Login sahifasiga yo'naltirilsin.

---

**Login sahifasi**

Quyidagi maydonlar bo'lsin:

* Username  
* Parol

Agar ma'lumotlar noto'g'ri bo'lsa, foydalanuvchiga xatolik xabari chiqarilsin.

Muvaffaqiyatli login qilgandan so'ng Bosh sahifaga yo'naltirilsin.

---

**Logout**

Logout bosilganda foydalanuvchi tizimdan chiqsin va Login sahifasiga qaytarilsin.

---

**Bosh sahifa**

Faqat login qilgan foydalanuvchilar kira oladi.

Sahifada quyidagi ma'lumotlar ko'rsatilsin:

* Foydalanuvchining ism va familiyasi  
* Username  
* Jami nechta kundalik yozuvi borligi  
* Oxirgi 5 ta yozuvi  
* "Yangi kundalik qo'shish" tugmasi

---

**Kundaliklar ro'yxati sahifasi**

Faqat login qilgan foydalanuvchi kira oladi.

Sahifada faqat o'zining kundalik yozuvlari chiqishi kerak.

Har bir yozuv uchun quyidagilar ko'rsatilsin:

* Sarlavha  
* Kayfiyat  
* Muhim yoki oddiy ekanligi  
* Yaratilgan sana

Har bir yozuv yonida:

* Batafsil  
* Tahrirlash  
* O'chirish

tugmalari bo'lsin.

---

**Yangi kundalik yozuv qo'shish sahifasi**

Quyidagi maydonlar bo'lsin:

* Sarlavha  
* Matn  
* Kayfiyat  
* Muhim

Muallif avtomatik ravishda login qilgan foydalanuvchi bo'lsin.

Yozuv muvaffaqiyatli saqlangandan so'ng Kundaliklar ro'yxatiga o'tilsin.

---

**Kundalik tafsilotlari sahifasi**

Quyidagi ma'lumotlar ko'rsatilsin:

* Sarlavha  
* Matn  
* Kayfiyat  
* Muhim yoki oddiy  
* Muallif  
* Yaratilgan sana

Pastki qismida:

* Tahrirlash  
* O'chirish

tugmalari bo'lsin.

---

**Kundalikni tahrirlash sahifasi**

Faqat quyidagi maydonlarni o'zgartirish mumkin:

* Sarlavha  
* Matn  
* Kayfiyat  
* Muhim

Muallif va yaratilgan sana o'zgarmasligi kerak.

---

**Kundalikni o'chirish sahifasi**

O'chirishdan oldin tasdiqlash oynasi chiqsin.

Tasdiqlangandan keyin yozuv o'chirilsin va foydalanuvchi Kundaliklar ro'yxatiga qaytarilsin.

---

**Ruxsatlar (Authorizations)**

* Login qilmagan foydalanuvchi kundalik sahifalariga kira olmasligi kerak.  
* Har bir foydalanuvchi faqat o'zining kundaliklarini ko'rishi kerak.  
* Boshqa foydalanuvchining yozuvini URL orqali ochishga uringanda ruxsat berilmasligi kerak.  
* Boshqa foydalanuvchining yozuvini tahrirlash mumkin emas.  
* Boshqa foydalanuvchining yozuvini o'chirish mumkin emas.

