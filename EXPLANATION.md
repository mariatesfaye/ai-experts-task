## What was the bug?
I started by reading the client and test files, and the bug showed up in how API auth tokens were handled. The client only understood OAuth2Token objects. If a token was stored as a plain dict, the request path skipped both expiry handling and header generation.

## Why did it happen?
I verified that with the existing failing dict-token test, then I added one more focused test for the valid-dict case. That gave me coverage for both outcomes: a stale dict should refresh, and a valid dict should still produce the Authorization header.

## Why does the fix solve it?
I fixed it by adding a very small normalization step in the client. Before checking expiry or building headers, I convert a dict-shaped token into an OAuth2Token object. After that the existing logic works as intended without changing the public API or refactoring unrelated code.

## One realistic case/edge case the tests still don't cover
One realistic case I still do not cover is malformed dict data, for example a token dict missing access_token or expires_at. Right now the code assumes the dict shape is valid.