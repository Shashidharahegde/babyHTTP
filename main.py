import socket
import os

f = open("hello.html", "r", encoding='utf-8').read()
fs = f.encode("utf-8")


#First we ask the OS for a network socket
# Dear OS, create an IPv4 TCP socket for me.

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM, 0)

# “Allow this socket to reuse the same address/port sooner after the program exits.”
# Dear OS, when I bind this server socket, let me reuse this port/address if it is safe.


s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
# Without it, you may sometimes get: OSError: Address already in use

# We attach this server socket `s` to specific locla IP address and port -> Socket is like shop, IP is street address

#listen() starts listening incoming TCP connections for this socket

s.bind (('0.0.0.0', 8080))
s.listen(1)


# Wait for one client to connect.
while True:
    client, address = s.accept()

    try:
        request_data = client.recv(1024)
        request_text = request_data.decode("utf-8", errors="replace")

        response = (
            b"HTTP/1.1 200 OK\r\n"
            b"Content-Type: text/html; charset=utf-8\r\n"
            #+ f"Content-Length: {len(body_bytes)}\r\n".encode("utf-8")
            + b"Connection: close\r\n"
            + b"\r\n"
            + fs
        )

        client.sendall(response)

    except Exception as e:
        print("Error:", e)

    finally:
        client.close()


# with statement closes the after the action is finished. This will release the resource after the intended action is done. This is done using __enter__ and __exit__
# Context manager 