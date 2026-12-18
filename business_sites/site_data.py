"""Shahar tadbirlari: boshlang‘ich matn, katalog va savol-javoblar.

Admin panelda profil, katalog yoki savollar kiritilsa, saytda o‘shalar ko‘rinadi.
Narxlar namuna sifatida berilgan: ishga tushirishdan oldin haqiqiysiga almashtiring.
"""

# items: (nomi, tavsifi, narxi, bo‘limi, qisqa ma’lumot)   faq: (savol, javob)
SITE = {'slug': 'local-events',
 'title': 'Shahar tadbirlari',
 'category': 'Konsert, master-klass va festivallar',
 'color': '#ff3d7f',
 'hero': 'Bu hafta shaharda nima bor?',
 'description': 'Konsertlar, ko‘rgazmalar, master-klasslar va oilaviy festivallar bir joyda. Chipta band qiling yoki tadbiringizni e’longa qo‘shing.',
 'phone': '+998 90 000 00 00',
 'address': 'Toshkent shahri',
 'hours': 'Kassa: har kuni, 11:00–20:00',
 'fonts': 'family=Dela+Gothic+One&family=Wix+Madefor+Text:wght@400;600;700',
 'payments': True,
 'has_script': False,
 'labels': {'catalog': 'Afisha',
            'cta': 'Chipta band qilish',
            'item': 'Chipta band qilish',
            'contact': 'Chipta band qilish',
            'contact_text': 'Tadbir, sana va chiptalar sonini yozing. Kassir band qilishni tasdiqlab, qo‘ng‘iroq qiladi.',
            'catalog_text': 'Narx bir chipta uchun. Chiptalar soni cheklangan.',
            'details': 'Tadbir',
            'submit': 'Band qilish',
            'faq': 'Ko‘p so‘raladigan savollar',
            'visit': 'Tadbiringizni e’lon qilmoqchimisiz?',
            'visit_text': 'Afishaga tadbir qo‘shish uchun qo‘ng‘iroq qiling yoki formada yozing.',
            'search': 'Tadbir yoki joy...',
            'note': ''},
 'items': [('Jazz kechasi', 'Mahalliy kvartet, Alisher Navoiy bog‘idagi sahna.', '120 000 so‘m', 'Konsert', 'Shanba, 19:00'),
           ('Sopol master-klassi', '2 soatda o‘z kosangizni yasaysiz.', '250 000 so‘m', 'Master-klass', 'Yakshanba, 11:00'),
           ('Bolalar festivali', 'O‘yinlar, teatr va ertak soati.', '50 000 so‘m', 'Oilaviy', 'Yakshanba, 10:00'),
           ('Fotoko‘rgazma', 'Eski Toshkent suratlari.', '30 000 so‘m', 'Ko‘rgazma', 'Har kuni, 10:00–18:00'),
           ('Stand-up kecha', 'Yangi chiqishlar, 18+.', '150 000 so‘m', 'Konsert', 'Juma, 20:00')],
 'faq': [('Chiptani qanday olaman?', 'Band qilganingizdan keyin kassa yoki tadbir kirishida ism va telefon bo‘yicha olasiz.'),
         ('Bolalar bilan kelsa bo‘ladimi?', 'Oilaviy tadbirlarda ha. 18+ belgili tadbirlarga kirish mumkin emas.'),
         ('Tadbir bekor bo‘lsa-chi?', 'Chipta pulini to‘liq qaytaramiz yoki boshqa sanaga o‘tkazamiz.')]}
