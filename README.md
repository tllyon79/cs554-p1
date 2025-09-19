# Project 1 Starter – EC2 REST Converter

This is a minimal Python/Flask service that converts pounds (lbs) to kilograms (kg).

## Run locally

```bash
python wsgi.py
```
The script will automatically detect missing dependencies and attempt to install them. 
Should this fail, you may need to run
```bash
python -m ensurepip
python -m pip install flask waitress
```

Then test:

```bash
curl "http://localhost:8080/convert?lbs=150"
```

## Deploy on EC2

1. Launch EC2 (Amazon Linux 2 or Ubuntu).
2. Install Python 3.x (tested with Python 3.9.23).
3. Clone or copy this repo to EC2 instance.
4. (Optional) Create and activate a virtual environment using `virtualenv` package.
5. Run `python wsgi.py`.
6. Adjust Security Group to allow inbound TCP/8080 (or use NGINX reverse proxy for port 80).

## Run as a Linux service
1. Create a virtual environment using `virtualenv ~/venv`
2. Activate the venv with `source ~/venv/bin/activate`
3. Install Gunicorn with `python -m pip install gunicorn`
4. Write the following file into `/etc/systemd/system/<name>.service`
    ```
    [Unit]
    Description=CS554 Project 1 Service
    After=network.target
    [Service]
    User=ec2-user
    WorkingDirectory=/home/ec2-user
    ExecStart=/home/ec2-user/venv/bin/gunicorn --workers=1 wsgi:app
    Environment="PORT=8080"
    Restart=always
    
    [Install]
    WantedBy=multi-user.target
    ```
5. Restart and activate systemd daemons.