from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_router
from app.core.config import get_settings
from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.models.product import Product

settings = get_settings()

app = FastAPI(title=settings.project_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SEED_PRODUCTS = [
    Product(title="Noise-Canceling Headphones X1", description="Over-ear ANC headphones with 30h battery, industry-leading active noise cancellation. Perfect for commutes and deep focus work.", brand="SoundNova", category="Audio", price=99.99, image_url="https://loremflickr.com/800/600/noise-canceling-headphones"),
    Product(title="Wireless Earbuds Pro", description="True wireless earbuds with 8h playback, fast-charge case, IPX5 water resistance and punchy bass for workouts.", brand="SoundNova", category="Audio", price=79.99, image_url="https://loremflickr.com/800/600/wireless-earbuds"),
    Product(title="Portable Bluetooth Speaker", description="360-degree room-filling sound with 24h battery, IPX7 waterproof and deep bass radiator. Great outdoor companion.", brand="BoomWave", category="Audio", price=59.99, image_url="https://loremflickr.com/800/600/bluetooth-speaker"),
    Product(title="Gaming Mouse Pro", description="Ergonomic gaming mouse with 12000 DPI optical sensor, 7 programmable buttons and customizable RGB lighting.", brand="HexaGear", category="Accessories", price=49.99, image_url="https://loremflickr.com/800/600/gaming-mouse"),
    Product(title="Mechanical Keyboard 75%", description="Compact hot-swappable keyboard with tactile brown switches, per-key RGB and a sleek aluminium top plate.", brand="KeyForge", category="Accessories", price=89.99, image_url="https://loremflickr.com/800/600/mechanical-keyboard"),
    Product(title="USB-C Hub 7-in-1", description="Expand your laptop with 3x USB-A 3.0, HDMI 4K, SD and microSD slots and 100W PD pass-through charging.", brand="NexaLink", category="Accessories", price=39.99, image_url="https://loremflickr.com/800/600/usb-c-hub"),
    Product(title="Laptop Stand Adjustable", description="Ergonomic aluminium stand with 6 height settings, foldable design and heat-dissipating open frame.", brand="ErgoDesk", category="Accessories", price=34.99, image_url="https://loremflickr.com/800/600/laptop-stand"),
    Product(title="4K Webcam Ultra", description="Crystal-clear 4K 30fps webcam with autofocus, dual noise-canceling mics and a privacy shutter for streaming or video calls.", brand="VisionHub", category="Peripherals", price=129.99, image_url="https://loremflickr.com/800/600/webcam"),
    Product(title="LED Monitor Light Bar", description="USB-powered monitor light bar with automatic ambient dimming, zero-glare and warm-to-cool colour temperature.", brand="BrightWork", category="Peripherals", price=44.99, image_url="https://loremflickr.com/800/600/monitor-light"),
    Product(title="Smartwatch Active S", description="GPS fitness smartwatch with heart-rate, SpO2, sleep tracking and 7-day battery. Water-resistant to 50m.", brand="PulseOne", category="Wearables", price=149.00, image_url="https://loremflickr.com/800/600/smartwatch"),
]


@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if db.query(Product).count() == 0:
            db.add_all(SEED_PRODUCTS)
            db.commit()
    finally:
        db.close()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


app.include_router(api_router, prefix=settings.api_v1_prefix)
