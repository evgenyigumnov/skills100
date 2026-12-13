# Server port configuration

The server reads `PORT` as a decimal integer. If `PORT` is unset, empty, or contains only whitespace, the server uses port `8080`. A nonblank value with surrounding whitespace is accepted after trimming. Port values are configuration data; Python expressions are not part of the supported format.
