# Assignment 1 - HTTP by Hand (`curl -i`)

**API:** JSONPlaceholder, a public read-only REST/JSON practice API: <https://jsonplaceholder.typicode.com/>  
**Method:** `GET` for every request; no data is created or changed.  
**Checked:** 11 December 2026.

> **Capture accuracy note:** The endpoint response bodies and successful status/content-type metadata below were checked against the live API. This workspace cannot make outbound shell `curl` connections, so it cannot record the machine-specific response headers (such as `date`, `etag`, `content-length`, and server/proxy headers) from an actual local `curl -i` run. The commands are exact and reproducible. Run `scripts/capture_http_log.sh` on your Mac before final submission; it writes the complete response headers and bodies to `http-log-live.txt`. Replace the abbreviated header blocks below with that output if your instructor requires the literal terminal capture. No dynamic headers have been invented.

## Request 1 - Retrieve one post

**Request command**

```bash
curl -i -H 'Accept: application/json' 'https://jsonplaceholder.typicode.com/posts/1'
```

**Request line and headers sent**

```http
GET /posts/1 HTTP/1.1
Host: jsonplaceholder.typicode.com
Accept: application/json
```

**Response body checked from the API**

```http
HTTP/2 200
content-type: application/json

{
  "userId": 1,
  "id": 1,
  "title": "sunt aut facere repellat provident occaecati excepturi optio reprehenderit",
  "body": "quia et suscipit\nsuscipit recusandae consequuntur expedita et cum\nreprehenderit molestiae ut ut quas totam\nnostrum rerum est autem sunt rem eveniet architecto"
}
```

**Meaning:** `200 OK` means the request succeeded. `Content-Type: application/json` tells the client to interpret the response body as JSON.

## Request 2 - Retrieve one user

**Request command**

```bash
curl -i -H 'Accept: application/json' 'https://jsonplaceholder.typicode.com/users/1'
```

**Request line and headers sent**

```http
GET /users/1 HTTP/1.1
Host: jsonplaceholder.typicode.com
Accept: application/json
```

**Response body checked from the API**

```http
HTTP/2 200
content-type: application/json

{
  "id": 1,
  "name": "Leanne Graham",
  "username": "Bret",
  "email": "Sincere@april.biz",
  "address": {
    "street": "Kulas Light",
    "suite": "Apt. 556",
    "city": "Gwenborough",
    "zipcode": "92998-3874",
    "geo": {"lat": "-37.3159", "lng": "81.1496"}
  },
  "phone": "1-770-736-8031 x56442",
  "website": "hildegard.org",
  "company": {
    "name": "Romaguera-Crona",
    "catchPhrase": "Multi-layered client-server neural-net",
    "bs": "harness real-time e-markets"
  }
}
```

**Meaning:** `200 OK` confirms the user resource was found. `Content-Type: application/json` identifies the body format as JSON.

## Request 3 - Retrieve comments for post 1

**Request command**

```bash
curl -i -H 'Accept: application/json' 'https://jsonplaceholder.typicode.com/comments?postId=1'
```

**Request line and headers sent**

```http
GET /comments?postId=1 HTTP/1.1
Host: jsonplaceholder.typicode.com
Accept: application/json
```

**Response body checked from the API**

```http
HTTP/2 200
content-type: application/json

[
  {
    "postId": 1,
    "id": 1,
    "name": "id labore ex et quam laborum",
    "email": "Eliseo@gardner.biz",
    "body": "laudantium enim quasi est quidem magnam voluptate ipsam eos\ntempora quo necessitatibus\ndolor quam autem quasi\nreiciendis et nam sapiente accusantium"
  },
  {
    "postId": 1,
    "id": 2,
    "name": "quo vero reiciendis velit similique earum",
    "email": "Jayne_Kuhic@sydney.com",
    "body": "est natus enim nihil est dolore omnis voluptatem numquam\net omnis occaecati quod ullam at\nvoluptatem error expedita pariatur\nnihil sint nostrum voluptatem reiciendis et"
  },
  {
    "postId": 1,
    "id": 3,
    "name": "odio adipisci rerum aut animi",
    "email": "Nikita@garfield.biz",
    "body": "quia molestiae reprehenderit quasi aspernatur\naut expedita occaecati aliquam eveniet laudantium\nomnis quibusdam delectus saepe quia accusamus maiores nam est\net cum ducimus et vero voluptates excepturi deleniti ratione"
  },
  {
    "postId": 1,
    "id": 4,
    "name": "alias odio sit",
    "email": "Lew@alysha.tv",
    "body": "non et atque\noccaecati deserunt quas accusantium unde odit nobis qui voluptatem\nquia voluptas consequuntur itaque dolor\net qui rerum deleniti ut occaecati"
  },
  {
    "postId": 1,
    "id": 5,
    "name": "vero eaque aliquid doloribus et culpa",
    "email": "Hayden@alysha.tv",
    "body": "harum non quasi et ratione\ntempore iure ex voluptates in ratione\nharum architecto fugit inventore cupiditate\nvoluptates magni quo et"
  }
]
```

**Meaning:** `200 OK` means the filtered collection was returned. `Content-Type: application/json` means the array and its objects are JSON data.

## Request 4 - Retrieve one album

**Request command**

```bash
curl -i -H 'Accept: application/json' 'https://jsonplaceholder.typicode.com/albums/1'
```

**Request line and headers sent**

```http
GET /albums/1 HTTP/1.1
Host: jsonplaceholder.typicode.com
Accept: application/json
```

**Response body checked from the API**

```http
HTTP/2 200
content-type: application/json

{
  "userId": 1,
  "id": 1,
  "title": "quidem molestiae enim"
}
```

**Meaning:** `200 OK` means the album resource exists. `Content-Type: application/json` tells the caller that the returned object is JSON.

## Request 5 - Deliberately request a resource that does not exist

**Request command**

```bash
curl -i -H 'Accept: application/json' 'https://jsonplaceholder.typicode.com/posts/99999999'
```

**Request line and headers sent**

```http
GET /posts/99999999 HTTP/1.1
Host: jsonplaceholder.typicode.com
Accept: application/json
```

**Response to verify with the local curl capture**

```http
HTTP/2 404
[copy the actual Content-Type header here if the server sends one]

[copy the exact response body here; a 404 response may have an empty body]
```

**Meaning:** `404 Not Found` means the requested post does not exist. `Content-Type`, when present, describes the format of the error body; if the server sends no body and no `Content-Type`, there is no response representation to parse. The exact header/body for this deliberately invalid path must be copied from the local `curl -i` capture rather than guessed.

## Status and Content-Type summary

| Request | Expected status | What the status means | Content-Type meaning |
|---|---:|---|---|
| Post 1 | 200 | Request succeeded; post was returned. | `application/json`: response is JSON. |
| User 1 | 200 | Request succeeded; user was returned. | `application/json`: response is JSON. |
| Comments for post 1 | 200 | Request succeeded; comment collection was returned. | `application/json`: response is a JSON array. |
| Album 1 | 200 | Request succeeded; album was returned. | `application/json`: response is JSON. |
| Missing post | 404 | Requested resource was not found. | Copy the actual header; it describes the error body if one exists. |

## Recreate the full terminal capture

From the repository root on macOS, run:

```bash
bash scripts/capture_http_log.sh
```

The script runs all five `curl -i` requests and writes the complete live header/body transcript to `http-log-live.txt`. Check the 404 response and update Request 5 above with the exact header/body returned by your network.
