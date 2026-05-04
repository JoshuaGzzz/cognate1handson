# Cloud Portal Project
### BatState-U Lab: Data Persistence and Service Recovery in Cloud Systems

---

## 📁 Project Structure

```
cloud_portal_project/
├── cloud_app/
│   ├── app.py              ← Flask backend (Python)
│   └── requirements.txt    ← Python dependencies
├── frontend/
│   └── cloud_portal.html   ← Static frontend served by Apache (or open directly)
├── db/
│   └── setup.sql           ← MySQL database + table creation script
├── systemd/
│   └── cloudportal.service ← systemd service file (for VM deployment)
└── README.md
```

---

## 🖥️ Running Locally in VS Code (Windows/Mac)

> You need **Python 3**, **MySQL**, and a terminal.

### 1. Install MySQL locally
- Download from: https://dev.mysql.com/downloads/mysql/
- Or use XAMPP / WAMP which includes MySQL.

### 2. Set up the database
Open your MySQL client and run:
```bash
mysql -u root -p
```
Then paste the contents of `db/setup.sql`, or run:
```bash
mysql -u root -p < db/setup.sql
```

### 3. Install Python dependencies
```bash
cd cloud_app
pip install -r requirements.txt
```

### 4. Run the Flask server
```bash
cd cloud_app
python app.py
```
Flask will start at: **http://localhost:5000**

### 5. Open the frontend
- Open `frontend/cloud_portal.html` directly in your browser.
- The `BACKEND_URL` in the HTML is already set to `http://localhost:5000` — no changes needed for local dev.

---

## 🖧 Deploying to Ubuntu VM (Original Lab Setup)

### 1. Install dependencies
```bash
sudo apt update && sudo apt install apache2 mysql-server python3-pip -y
pip3 install flask mysql-connector-python flask-cors --break-system-packages
```

### 2. Set up the database
```bash
sudo mysql -u root -p < db/setup.sql
```

### 3. Deploy the Flask app
```bash
mkdir ~/cloud_app
cp cloud_app/app.py ~/cloud_app/
```

### 4. Deploy the frontend
```bash
sudo chown -R $USER:$USER /var/www/html
cp frontend/cloud_portal.html /var/www/html/cloud_portal.html
```
Then edit the `BACKEND_URL` in the HTML to use your VM's IP:
```js
const BACKEND_URL = 'http://<YOUR-VM-IP>:5000';
```

### 5. Set up the systemd service
Edit `systemd/cloudportal.service` — replace `kurtuser` with your actual username.
```bash
sudo cp systemd/cloudportal.service /etc/systemd/system/cloudportal.service
sudo systemctl daemon-reload
sudo systemctl enable cloudportal
sudo systemctl start cloudportal
```

### 6. Verify the service
```bash
sudo systemctl status cloudportal
```

---

## 🔌 API Endpoints

| Method | Route       | Description                          |
|--------|-------------|--------------------------------------|
| GET    | `/health`   | Returns RAM usage + logs to MySQL    |
| POST   | `/add_log`  | Accepts `{ "message": "..." }` JSON, saves to DB |

---

## 🗄️ Database Schema

**Table: `access_logs`**

| Column           | Type         | Notes                        |
|------------------|--------------|------------------------------|
| `id`             | INT (PK, AI) | Auto-incremented             |
| `access_time`    | TIMESTAMP    | Auto-set on insert           |
| `user_ip`        | VARCHAR(50)  | Client IP address            |
| `status_message` | VARCHAR(255) | Manual log message (Lab 2)   |

---

## 📝 Individual Analysis Answers (Lab Assessment 2)

**Q1: Why is SQL safer than a .txt file for storing Cloud Events?**
A SQL database provides ACID guarantees (Atomicity, Consistency, Isolation, Durability), structured querying, concurrent access control, and automatic crash recovery. A `.txt` file has no locking mechanism — simultaneous writes can corrupt it, and there's no rollback if a write fails mid-operation.

**Q2: How does POST change the statefulness vs. GET?**
A GET request is stateless and read-only — it retrieves data without modifying server state. Adding a POST method introduces *write statefulness*: the server now accepts, validates, and persists client-submitted data into the database, making the application genuinely stateful across sessions.

**Q3: What happens if Flask runs manually in a terminal?**
If Flask is started manually (e.g., `python app.py`), it runs as a child process of that terminal session. Closing the terminal sends a SIGHUP signal, killing the process. For a real cloud server, this is critical — any disconnection, session timeout, or reboot takes the entire service offline. Using `systemd` decouples the service lifecycle from any user session, ensuring it restarts automatically on failure or reboot.
