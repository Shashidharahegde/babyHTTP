# Building a Tiny HTTP Server

## Why did I want to build an HTTP server?

I have always been that guy who wants to get to the root of things. I never liked just using something without understanding what is actually happening behind the scenes.

The Internet was one of those things that always felt almost magical to me.

How can I sit in Bangalore and watch something happening live in Texas? What is `www`? What is HTTP? What actually happens when I type a URL and press Enter? Where does the request go? Who responds? Is there a tiny internet elf carrying my HTML?

This curiosity slowly pushed me into a wormhole. I started reading about networks, IP addresses, ports, TCP, DNS, browsers, servers, requests, responses, and suddenly the Internet started looking less like magic and more like a very beautiful mess of rules and computers talking to each other.

After going through all of that, I finally thought:

> Instead of only reading about it, let me build a tiny HTTP server myself and see what really happens when a browser talks to a server.

---

## How does the Internet work?

There is a belief that every new technology starts out in the military before it reaches normal people.

I do not know how accurate that is, but for the Internet, it is kind of close.

The Internet started from a US defense research project called **ARPANET** in the 1960s.

The word **Internet** comes from the idea of an **interconnected network** of computers.

In simple words:

> **Internet = network of networks**

Yes, the Internet is basically a huge bunch of computers and devices connected together.

When I say computers, I do not only mean the normal computer with a keyboard, mouse, screen, Windows, Linux, RGB lights, stickers, and emotional damage.

At its core, a computer is anything that can:

- receive data
- process data
- follow instructions
- generate output

So technically, many things are computers:

- your laptop
- your phone
- a router
- a smart TV
- a PlayStation
- a server

A WiFi router is a tiny computer whose whole personality is forwarding data and randomly blinking lights at 2 AM.

---

## What is a server?

A server is also a computer.

But a server can also mean a **program**.

This is important.

Sometimes when we say server, we mean the physical machine.

Sometimes we mean the program running on that machine.

For example:

> The server is down.

This could mean the actual computer is dead.

Or it could mean the server program crashed because someone forgot a semicolon somewhere.

Both are possible.

Both are painful.

---

## Network

Now let us talk about networks.

Just like:

- a bunch of planets around a star create a solar system
- a bunch of solar systems create a galaxy
- a bunch of galaxies create a cluster of galaxies

Similarly:

- a bunch of computers connected to each other form a small network
- a bunch of small networks connected together form a bigger network
- a bunch of bigger networks connected together form an even bigger network

And when this keeps happening at a very large scale, we get the Internet.

So the Internet is not one giant computer sitting somewhere in America with a label saying:

```txt
DO NOT TURN OFF
```

It is a massive collection of networks connected to each other.

Your home WiFi is a small network.

Your college or office has a bigger network.

Your Internet Service Provider has an even bigger network.

Different Internet Service Providers connect with each other.

Big companies have their own networks.

Data centers have their own networks.

All of these networks talk to each other.

That big mess of connected networks is what we call the Internet.

Beautiful mess.

---

## Communication

Now the question is:

> How do these computers actually talk?

Humans use languages like English, Hindi, Spanish, etc.

Computers also need rules to talk to each other.

These rules are called **protocols**.

A protocol is just a fancy word for:

> Rules both sides agree to follow.

For example, when two people talk on a phone call, there are basic rules:

- one person speaks
- the other listens
- then the other person speaks

If both people scream at the same time, it becomes a podcast.

Computers also need rules like this.

On the Internet, these rules are called **network protocols**.

Some common protocols are:

- IP
- TCP
- UDP
- HTTP
- HTTPS
- DNS

A protocol tells computers:

- how to send data
- how to receive data
- how to understand the data
- what to do if something goes wrong

Without protocols, computers would just throw random bytes at each other and hope for the best.

---

## Data travels in packets

When you send something over the Internet, the whole thing usually does not travel as one big piece.

It gets broken into smaller pieces called **packets**.

Think of it like sending a big book through courier.

Instead of sending the whole book as one giant block of paper, you tear it into pages, number the pages, send them separately, and then the receiver puts them back in order.

That is a rough idea of how packets work.

For example, when you open a webpage, the HTML, CSS, JavaScript, images, fonts, and all other files travel through the network in smaller chunks.

Your computer receives those chunks and puts everything together.

So when you watch a video online, your computer is not receiving one giant video file in one shot.

It receives many small pieces continuously.

That is why sometimes the video plays smoothly, and sometimes it stops and loads.

---

## Internet vs Web

Small correction.

The Internet and the Web are not exactly the same thing.

The **Internet** is the huge network of networks.

The **Web** is one thing that runs on top of the Internet.

The Web uses technologies like:

- HTTP
- HTTPS
- HTML
- CSS
- JavaScript
- browsers
- web servers

So when you open a website, you are using the Web.

But when you send an email, play an online game, use SSH, or make a video call, those things also use the Internet.

They are just not necessarily the Web.

So:

```txt
Internet = roads, cables, routers, networks, and infrastructure
Web      = websites and web pages traveling over that infrastructure
```

Basically:

> The Internet is the road system.  
> The Web is one very popular type of vehicle driving on those roads.

And yes, sometimes that vehicle has 47 tracking scripts and takes 8 seconds to load a button.

---

## What is a web server?

A web server is a program that listens for HTTP requests and sends HTTP responses.

That is it.

That is the core idea.

A browser asks:

```txt
Hey server, give me /.
```

The server replies:

```txt
Sure, here is some HTML.
```

The browser receives the HTML and renders the page.

When you visit:

```txt
http://127.0.0.1:8080/
```

your browser becomes the client.

Your Python program becomes the server.

The browser sends an HTTP request.

The server sends back an HTTP response.

Very fancy.

Very dramatic.

But fundamentally, it is just text going back and forth over a TCP connection.

---

## To build an HTTP server

The simplest HTTP server does these things:

1. Create a listening socket
2. Bind it to an IP address and port
3. Listen for incoming client connections
4. Accept a client connection
5. Read the HTTP request data
6. Parse the HTTP request
7. Decide what response to send
8. Format and send the HTTP response
9. Handle errors and close the connection properly

In free-flowing human words:

```txt
Listen for requests
-> Accept a connection
-> Read data from the client
-> Understand what the client asked for
-> Decide what to send back
-> Format an HTTP response
-> Send it
-> Close the connection properly
```

Also, yes, errors will happen.

Because computers are just rocks we tricked into thinking using electricity.

---

## Step 1: Create the listening server

First, we need to decide what kind of network addresses our socket understands.

A network address usually means an IP address plus a port.

Example:

```txt
127.0.0.1:8080
```

Here:

```txt
127.0.0.1 = IP address
8080      = port
```

The IP address tells us which machine.

The port tells us which program on that machine.

Because one computer can run many network programs at the same time:

- your browser
- your music app
- your game
- your tiny HTTP server

All of them may use the network.

So the port is like a door number.

The IP address is like the building address.

The port is the specific door.

The socket is like the door your program opens and waits behind.

Socket analogy:

```txt
IP address = building address
Port       = door number
Socket     = door / communication endpoint
Server     = shopkeeper waiting behind the door
```

Not perfect.

But good enough to survive breakfast.

---

## Socket

Python has a `socket` module.

The `socket()` function can take 3 arguments:

```python
socket.socket(address_family, socket_type, protocol)
```

The main ideas are:

### Address family

What kind of addresses are we using?

Examples:

- IPv4
- IPv6
- Unix socket

### Socket type

What kind of communication are we doing?

Examples:

- TCP stream
- UDP datagram
- raw socket

### Protocol

Usually we leave this as `0`, which means:

> Dear OS, choose the default protocol for this address family and socket type.

Examples:

```python
socket.socket(socket.AF_INET, socket.SOCK_STREAM, 0)   # IPv4 TCP
socket.socket(socket.AF_INET6, socket.SOCK_STREAM, 0)  # IPv6 TCP
socket.socket(socket.AF_UNIX, socket.SOCK_STREAM, 0)   # Local IPC socket
```

For our tiny HTTP server, we use:

```python
socket.socket(socket.AF_INET, socket.SOCK_STREAM, 0)
```

This means:

```txt
AF_INET     = IPv4
SOCK_STREAM = TCP
0           = use default protocol
```

HTTP usually runs over TCP.

So this makes sense.

HTTP over TCP is the normal thing.

HTTP over vibes is not currently supported.

---

## Binding the socket

After creating the socket, we bind it to an IP address and port.

Example:

```python
server.bind(("127.0.0.1", 8080))
```

This means:

> I want this server to listen on `127.0.0.1`, port `8080`.

`127.0.0.1` is the loopback address.

That means:

> This same machine.

So if your server binds to:

```txt
127.0.0.1:8080
```

then only your own machine can connect to it using:

```txt
http://127.0.0.1:8080/
```

or:

```txt
http://localhost:8080/
```

But in the code, we use:

```python
s.bind(("0.0.0.0", 8080))
```

This is different.

`0.0.0.0` means:

> Listen on all IPv4 network interfaces on this machine.

So the server can accept connections from:

- `127.0.0.1`
- your LAN IP, like `192.168.1.20`
- other available IPv4 interfaces

Basically:

```txt
127.0.0.1 = only my own machine
0.0.0.0   = all available IPv4 interfaces on my machine
```

So if you bind to `0.0.0.0`, you can still open:

```txt
http://127.0.0.1:8080/
```

from the same computer.

And another device on the same WiFi might be able to open:

```txt
http://YOUR_LOCAL_IP:8080/
```

assuming firewall and network settings allow it.

---

## Listening

After binding, we call:

```python
s.listen(1)
```

This tells the OS:

> Start listening for incoming TCP connections on this socket.

The `1` is the backlog.

Roughly speaking, it means how many pending connections the OS can keep waiting before your program accepts them.

For a tiny toy server, `1` is okay.

For a real server, this would be much higher.

Real servers have to deal with many clients at the same time.

Our server is tiny.

It is not trying to become AWS.

It is just trying to serve one HTML file and feel useful.

---

## What happens when the browser visits the URL?

When you type:

```txt
http://127.0.0.1:8080/
```

this means:

```txt
scheme / protocol: http
host / IP:         127.0.0.1
port:              8080
path:              /
```

Because the URL starts with `http://`, the browser knows it should use HTTP.

For normal HTTP, the browser uses TCP underneath.

So before HTTP data is sent, TCP creates a connection.

Internally, TCP does a 3-way handshake:

```txt
Client -> Server: SYN
Server -> Client: SYN-ACK
Client -> Server: ACK
```

After this, a TCP connection exists.

Now the browser can send an HTTP request.

---

## Accepting a connection

In the server code, we do:

```python
client, address = s.accept()
```

This line waits until a client connects.

When a browser connects, `accept()` returns two things:

- `client`
- `address`

`client` is a new socket used to talk to that specific browser.

`address` is information about the client, usually its IP address and port.

Important detail:

The original server socket keeps listening.

The new client socket is used for this one conversation.

So:

```txt
server socket = listens for new people entering the shop
client socket = talks to one specific customer
```

If the server socket is the shop entrance, the client socket is the actual conversation at the counter.

---

## Reading the HTTP request

Then we do:

```python
request_data = client.recv(1024)
```

This reads up to `1024` bytes from the client.

The browser may send something like:

```http
GET / HTTP/1.1
Host: 127.0.0.1:8080
User-Agent: some-browser
Accept: text/html
```

The first line is the most important for our tiny server:

```http
GET / HTTP/1.1
```

This means:

```txt
GET      = method
/        = path
HTTP/1.1 = HTTP version
```

The method tells the server what the client wants to do.

Common methods are:

```txt
GET     = give me something
POST    = here is some data
PUT     = replace something
DELETE  = delete something
```

For our tiny server, we only care about `GET`.

Because our server is simple.

It is not emotionally ready for `POST` requests.

---

## Parsing the request

Parsing means:

> Take raw text and understand its structure.

Our tiny server can parse just the first line.

Example:

```python
request_line = request_text.splitlines()[0]
method, path, version = request_line.split()
```

If the browser asks for `/`, we serve `hello.html`.

If the browser asks for something else, we can return `404 Not Found`.

This makes the server slightly less fake.

Still tiny.

But less fake.

---

## HTTP response

An HTTP response has 3 main parts:

1. Status line
2. Headers
3. Body

Example:

```http
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
Content-Length: 123
Connection: close

<html>...</html>
```

The first line:

```http
HTTP/1.1 200 OK
```

means:

> Everything is fine. Here is your response.

The headers give metadata.

For example:

```http
Content-Type: text/html; charset=utf-8
```

means:

> The body is HTML encoded using UTF-8.

```http
Content-Length: 123
```

means:

> The body is 123 bytes long.

This is useful because the browser knows exactly how much data to expect.

```http
Connection: close
```

means:

> After I send this response, I will close the TCP connection.

Then there is a blank line.

That blank line is very important.

It separates the headers from the body.

In HTTP, lines end with:

```txt
\r\n
```

That means carriage return + newline.

A blank line looks like:

```txt
\r\n
```

after the headers.

So the separation between headers and body is:

```txt
\r\n\r\n
```

Without this blank line, the browser gets confused.

---

## What this server can do

This server can:

- create a TCP socket
- bind to port `8080`
- listen for browser connections
- accept a client
- read an HTTP request
- parse the request line
- respond with `hello.html`
- return `404 Not Found` for unknown paths
- return `405 Method Not Allowed` for methods other than `GET`
- include proper HTTP response headers
- close the connection cleanly

It is basically a baby web server.

Small.

Confused.

But alive.

---

## What this server cannot do

This server is still very limited.

It cannot:

- handle many clients at the same time
- support HTTPS
- serve CSS, JavaScript, images, or other files automatically
- protect against malicious requests
- properly handle very large HTTP requests
- implement all of HTTP

Real web servers like Nginx, Apache, Caddy, and production frameworks handle a lot more complexity.

But building a tiny server from scratch is useful because it removes the ambiguity of not understanding how the web works at a higher level.

At the basic level, it is:

```txt
socket -> request bytes -> parse -> response bytes -> close
```

That is the heart of it.

Everything else is layers, features, optimizations, security, caching, TLS, compression, routing, logging, load balancing, and it goes on.

---

## Final mental model

When you open:

```txt
http://127.0.0.1:8080/
```

this happens:

1. Browser sees `http://`
2. Browser decides to use HTTP over TCP
3. Browser connects to `127.0.0.1` on port `8080`
4. TCP does the 3-way handshake
5. Your Python server accepts the connection
6. Browser sends an HTTP request
7. Server reads the request
8. Server checks the method and path
9. Server loads `hello.html`
10. Server builds an HTTP response
11. Server sends the response bytes
12. Browser receives the response
13. Browser renders the HTML
14. Server closes the connection

And that is your tiny HTTP server.

A small program listening on a port, waiting for a browser to say:

```txt
please give HTML
```

And the server gives it.
