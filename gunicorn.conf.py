# gunicorn.conf.py  — production configuration

import multiprocessing

# Server socket
bind = "0.0.0.0:8000"

# Workers: 2-4 × CPU cores is the standard recommendation
workers = multiprocessing.cpu_count() * 2 + 1
worker_class = "sync"

# Timeouts
timeout = 30
keepalive = 5

# Logging
accesslog = "-"   # stdout
errorlog  = "-"   # stderr
loglevel  = "info"

# Process naming
proc_name = "riddle_app"

# Reload on code changes (set False in prod, True in staging)
reload = False
