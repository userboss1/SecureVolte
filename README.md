# SecureVolt Hub

SecureVolt Hub is a Django-based management system for Electric Vehicle (EV) charging stations, parking slots, and service centers. It features a blockchain-backed booking system to ensure immutable and transparent transaction records.

## Features

- **Multi-Portal Access:** Custom panels for Admins, Charging Stations, Relay Stations, Parking Operators, and Service Centers.
- **Blockchain Integration:** Charging slot bookings are recorded on an Ethereum smart contract (via Ganache/Web3.py).
- **Mobile API:** RESTful endpoints for the SecureVolt Flutter app.
- **Service Management:** Track repairs, maintenance requests, and service feedbacks.
- **Smart Parking:** Manage and book EV-specific parking slots.

---

## Prerequisites

- **Python 3.10+**
- **MySQL Server**
- **Ganache** (for local blockchain)
- **Node.js/npm** (if using Ganache CLI)

---

## Installation & Setup

### 1. Database Setup
Ensure MySQL is running and create the database:
```sql
CREATE DATABASE secure_volt_hub;
```

### 2. Environment Setup
```bash
# Clone the repository and navigate to the root
cd secure-volt-hub-backend

# Create a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install django mysqlclient web3 pillow
```

### 3. Blockchain Setup
Start Ganache on port `7545` (default for workspace configuration):
```bash
ganache --port 7545
```
*Note: The application will fail to start if it cannot connect to Ganache during initialization.*

### 4. Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Initialize Groups & Superuser
Run the following to set up the necessary permission groups:
```bash
python manage.py shell -c "
from django.contrib.auth.models import Group
groups = ['admin', 'station', 'relay station', 'parking', 'service']
for g in groups:
    Group.objects.get_or_create(name=g)
"

# Create your admin account
python manage.py createsuperuser
```

---

## Running the Server

1. Start Ganache (if not already running).
2. Start the Django development server:
   ```bash
   python manage.py runserver 0.0.0.0:8000
   ```

### Access Points
- **Web Login:** `http://localhost:8000/myapp/login_get/`
- **Django Admin:** `http://localhost:8000/admin/`
- **Flutter API:** Set base URL to `http://<your-ip>:8000/myapp/`

---

## Project Structure

- `myapp/`: Core logic, models, and API views.
- `secure_volt/`: Project settings and root URL configuration.
- `templates/`: HTML templates for the web portals.
- `media/`: Storage for uploaded proofs and photos.
- `myapp/blockchain/`: Smart contracts and Web3 helper scripts.
