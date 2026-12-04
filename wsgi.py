# Gevent monkey-patch HƏR ŞEYDƏN ƏVVƏL olmalıdır — threading, socket, sqlite3
# import olunmazdan qabaq. Ona görə app.py-ı burda, bu faylın başında import edirik.
from gevent import monkey
monkey.patch_all()

from app import app  # noqa: E402  (import qəsdən patch_all()-dan sonradır)

if __name__ == "__main__":
    app.run()
