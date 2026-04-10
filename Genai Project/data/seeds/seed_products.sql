INSERT INTO products (title, description, brand, category, price, image_url)
VALUES
('Noise-Canceling Headphones X1', 'Over-ear ANC headphones with 30h battery life.', 'SoundNova', 'Audio', 99.99, 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e'),
('Gaming Mouse Pro', 'Ergonomic mouse with 12000 DPI and customizable RGB.', 'HexaGear', 'Accessories', 49.99, 'https://images.unsplash.com/photo-1527814050087-3793815479db'),
('4K Webcam Ultra', 'Sharp 4K webcam for streaming and remote meetings.', 'VisionHub', 'Peripherals', 129.99, 'https://images.unsplash.com/photo-1587825140708-dfaf72ae4b04'),
('Mechanical Keyboard 75%', 'Hot-swappable keyboard with tactile switches.', 'KeyForge', 'Accessories', 89.99, 'https://images.unsplash.com/photo-1511467687858-23d96c32e4ae'),
('Smartwatch Active S', 'Fitness tracking smartwatch with 7-day battery.', 'PulseOne', 'Wearables', 149.00, 'https://images.unsplash.com/photo-1523275335684-37898b6baf30')
ON CONFLICT DO NOTHING;
