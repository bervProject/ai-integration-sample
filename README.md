# ai-integration-sample

AI Integration Sample

## Alternatives

- [sample-js-py](./sample-js-py): A sample project demonstrating AI integration using a Python-based AI API and a JavaScript/Node.js backend.

### Javascript + Python

Python will be a core backend for AI, but the Node.js will be a core backend for data handling.

## Diagram

## Alternative 1

```mermaid
architecture-beta
    group backend(cloud)[API]
    group frontend(cloud)[Browser]

    service js(server)[Javascript] in backend
    service python(server)[Python] in backend

    service fe(cloud)[Frontend] in frontend

    fe:L -- R:js
    js:L -- R:python
```

## Alternative 2

```mermaid
architecture-beta
    group backend(cloud)[API]
    group frontend(cloud)[Browser]

    service js(server)[Javascript] in backend
    service python(server)[Python] in backend

    service fe(cloud)[Frontend] in frontend

    fe:L -- R:python
    fe:L -- R:js
```

## LICENSE

> MIT