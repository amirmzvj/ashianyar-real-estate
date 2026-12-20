"""Seed fictional demo data. Idempotent: safe to re-run.

Usage: python manage.py seed_demo
"""
from django.core.management.base import BaseCommand

from real_estate.models import Agent, Listing

AGENTS = [
    ("سارا محمدی", "09120000001", "4.9", "آپارتمان‌های تهران", "👩‍💼"),
    ("رضا کریمی", "09120000002", "4.8", "ویلاهای شمال", "👨‍💼"),
    ("مریم احمدی", "09120000003", "4.9", "پنت‌هاوس و لوکس", "👩‍💼"),
    ("علی رضایی", "09120000004", "4.7", "املاک تبریز و آذربایجان", "👨‍💼"),
]

# title, city, neighborhood, type, price, area, rooms, baths, year, icon, featured, agent_index, description
LISTINGS = [
    ("آپارتمان نوساز نورگیر نزدیک پارک", "تهران", "سعادت‌آباد", "apartment", 8_900_000_000, 118, 3, 2, 1403, "🏢", True, 0,
     "واحد جنوبی با نور مستقیم، لابی مجلل و دو پارکینگ سندی."),
    ("آپارتمان دنج در محلهٔ قدیمی", "تهران", "یوسف‌آباد", "apartment", 5_400_000_000, 86, 2, 1, 1398, "🏠", False, 0,
     "کوچهٔ آرام و مشجر، دسترسی عالی به مترو و بازار."),
    ("پنت‌هاوس با تراس بزرگ و چشم‌انداز شهر", "تهران", "زعفرانیه", "penthouse", 42_000_000_000, 320, 4, 3, 1402, "🌆", True, 2,
     "تراس ۶۰ متری، سقف بلند، آشپزخانهٔ جزیره‌ای و نگهبانی ۲۴ ساعته."),
    ("ویلا باغ با استخر در حومهٔ شهر", "کرج", "محمدشهر", "villa", 18_500_000_000, 450, 4, 3, 1401, "🏡", True, 1,
     "باغ ۸۰۰ متری با درختان میوه، استخر چهارفصل و آلاچیق."),
    ("ویلای جنگلی نزدیک دریا", "رشت", "زیباکنار", "villa", 12_900_000_000, 280, 3, 2, 1400, "🌲", False, 1,
     "چشم‌انداز جنگل، فاصلهٔ پنج دقیقه‌ای تا ساحل، مبلهٔ کامل."),
    ("آپارتمان دانشجویی اقتصادی", "تبریز", "ولیعصر", "apartment", 2_650_000_000, 68, 1, 1, 1396, "🏢", False, 3,
     "مناسب سرمایه‌گذاری و اجاره، نزدیک دانشگاه و مترو."),
    ("آپارتمان خانوادگی در خاوران", "تبریز", "خاوران", "apartment", 4_300_000_000, 124, 3, 2, 1402, "🏠", True, 3,
     "مجتمع نوساز با حیاط سبز، سالن ورزشی و پارکینگ مهمان."),
    ("دفتر کار مدرن در برج اداری", "تهران", "ونک", "office", 9_800_000_000, 95, 2, 1, 1401, "🏙️", False, 0,
     "پلان باز، اتاق جلسهٔ شیشه‌ای و دسترسی مستقیم به بزرگراه."),
    ("آپارتمان لوکس با ویوی کوه", "مشهد", "احمدآباد", "apartment", 6_700_000_000, 145, 3, 2, 1403, "🏢", False, 2,
     "طبقهٔ بالا با چشم‌انداز کوه، متریال درجه‌یک و روف‌گاردن."),
    ("خانهٔ ویلایی حیاط‌دار", "اصفهان", "مرداویج", "villa", 15_200_000_000, 360, 4, 2, 1399, "🏡", False, 1,
     "حیاط بزرگ با حوض و باغچه، زیرزمین قابل سکونت."),
    ("سوئیت نقلی مرکز شهر", "تهران", "انقلاب", "apartment", 2_980_000_000, 45, 1, 1, 1395, "🛋️", False, 0,
     "گزینهٔ اقتصادی برای سکونت یا اجاره در قلب شهر."),
    ("پنت‌هاوس دوبلکس با روف‌گاردن", "مشهد", "سجاد", "penthouse", 21_000_000_000, 240, 4, 3, 1402, "🌇", True, 2,
     "دوبلکس با پلهٔ داخلی، روف‌گاردن اختصاصی و جکوزی."),
]



class Command(BaseCommand):
    help = "Seed fictional demo data. Idempotent."

    def handle(self, *args, **options):
        agents = []
        for name, phone, rating, specialty, icon in AGENTS:
            agent, _ = Agent.objects.update_or_create(name=name, defaults={
                "phone": phone, "rating": rating, "specialty": specialty, "icon": icon,
            })
            agents.append(agent)
        for title, city, hood, type_, price, area, rooms, baths, year, icon, featured, agent_idx, desc in LISTINGS:
            Listing.objects.update_or_create(title=title, defaults={
                "city": city, "neighborhood": hood, "type": type_, "price": price,
                "area": area, "rooms": rooms, "baths": baths, "year": year, "icon": icon,
                "featured": featured, "agent": agents[agent_idx], "description": desc,
            })
        self.stdout.write(self.style.SUCCESS(f"Seeded {len(AGENTS)} agents, {len(LISTINGS)} listings."))
