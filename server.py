from http.server import ThreadingHTTPServer

from db import init_db
from handler import ExpenseHandler

if __name__ == "__main__":
    init_db()
    server = ThreadingHTTPServer(("0.0.0.0", 8000), ExpenseHandler)
    print("サーバー起動: http://0.0.0.0:8000/view")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nサーバーを停止しました")
    finally:
        server.server_close()