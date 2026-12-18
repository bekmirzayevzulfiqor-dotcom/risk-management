# risk-management
#bu loyiha riskni baholashga yordam beradi
# Axborot tizimlarini ishlab chiqish: Loyiha boshqaruvi va risklarni baholash

**Tayyorladi:** Bekmirzayev Zulfiqor (ATT-301)  
**Loyiha misoli (Case Study):** Talabalar davomati tizimi (MVP)

## 1. Loyiha pasporti (Project Charter)
- **Maqsad:** O‘qituvchilar uchun guruhlar bo‘yicha tezkor davomat olish va hisobot chiqarish veb-tizimini yaratish.
- **Metodologiya:** Agile (Scrum) — 4 ta haftalik sprint. Chunki interfeys va hisobot shakllari foydalanuvchi fikriga qarab aniqlashib boradi.
- **Cheklovlar (Uchburchak):**
  - **Ko‘lam (Scope):** Avtorizatsiya, guruhlar, davomat belgilash, CSV/Excel eksport.
  - **Vaqt (Time):** 4 hafta.
  - **Resurs (Cost):** 3 nafar talaba, bepul hosting (GitHub Pages / Render).

## 2. Loyiha rejasi (Gant diagrammasi)

```mermaid
gantt
    title Talabalar davomati tizimi — 4 haftalik reja
    dateFormat  YYYY-MM-DD
    section 1-bosqich: Tahlil va reja
    TZ va risklarni aniqlash       :a1, 2026-12-01, 4d
    Ma'lumotlar bazasi loyihasi    :a2, after a1, 3d
    section 2-bosqich: Ishlab chiqish
    Backend API (Avtorizatsiya)    :b1, 2026-12-08, 7d
    Frontend va davomat jadvali    :b2, 2026-12-10, 8d
    section 3-bosqich: Test va topshirish
    Testlash va xatolarni tuzatish :c1, 2026-12-18, 5d
    Hujjatlar va yakuniy himoya    :c2, after c1, 4d
