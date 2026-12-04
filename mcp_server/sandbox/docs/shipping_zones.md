# Shipping Zones & Transit SLAs

| Zone Code | Regions Covered | Standard Transit SLA | Express Transit SLA | Carrier Partner |
| :--- | :--- | :--- | :--- | :--- |
| **Z1** | India Domestic (`IN-*`) | 3–5 business days | 1–2 business days | BlueDart Surface/Air |
| **Z2** | North America (`US-*`, `CA-*`) | 6–9 business days | 2–3 business days | DHL Express |
| **Z3** | Europe & UK (`EU-*`, `UK-*`) | 7–10 business days | 3–4 business days | FedEx International |

Orders exceeding their Standard Transit SLA by more than 48 hours are automatically flagged as `delayed` in the `orders` table.
