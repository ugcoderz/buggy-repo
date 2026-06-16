# Buggy Test Repository

Synthetic repository for testing an autonomous bug detection / auto PR
system end to end. Structure mirrors the PS-01 example:

```
buggy-repo/
├── frontend/
│   └── src/
├── backend/
│   ├── app/
│   ├── auth/
│   └── database/
└── tests/
```

## Answer key: planted issues by category

### Functional bugs
- `backend/app/api.py`: `get_user_profile` and `get_user_profile_duplicate`
  access `user["email"]` with no None check (NullPointerException class).
- `backend/app/main.py`: `average_order_value` divides by zero on empty list.
- `backend/app/main.py`: `is_eligible_for_discount` always returns True
  (broken condition: `or True` at the end).
- `frontend/src/App.jsx`: `if (query = "")` assignment instead of comparison.
- `backend/auth/TokenService.java`: `getUserEmail` NPE when token not found.
- `backend/app/api.py`: `delete_account` has no input validation, missing
  edge case for absent/invalid `user_id`.
- `frontend/src/apiClient.js`: `fetchUser` never checks `response.ok`,
  broken error handling.

### Security vulnerabilities
- `backend/database/database.py`: SQL injection in `get_user_by_username`,
  `search_products`, and `delete_user` (string concat / f-string).
- `frontend/src/App.jsx`: XSS via `dangerouslySetInnerHTML` in `UserBio`.
- `backend/app/api.py`: XSS via unescaped HTML string building in
  `render_user_bio`.
- `backend/app/api.py`: CSRF gap in `update_email` (no token/origin check).
- `frontend/src/apiClient.js`: CSRF gap in `deleteUser`.
- `backend/auth/auth.py`, `middleware.py`: JWT expiry never verified
  (`verify_exp: False`) — matches the PDF's own auth bypass example.
- Hardcoded secrets: `backend/auth/auth.py` (`SECRET_KEY`),
  `frontend/src/apiClient.js` (`API_KEY`), `.env` (DB password, AWS keys,
  Stripe key), `backend/auth/TokenService.java` (`DB_PASSWORD`).
- `backend/auth/auth.py`: weak password hashing (unsalted MD5).
- `backend/auth/TokenService.java`: `validateToken` always returns true.

### Code quality problems
- Dead code: `unused_legacy_handler` (api.py), `UnusedLegacyBanner` (App.jsx).
- Duplicate code: `get_user_profile_duplicate` duplicates `get_user_profile`;
  `middleware.py` duplicates JWT decode logic from `auth.py`; `.bio` /
  `.bio-duplicate` duplicate CSS rules.
- Long method: `calculate_order_totals` mixes validation, calculation,
  logging, and formatting in one function.
- Circular dependency: `backend/auth/middleware.py` imports
  `backend/app/api.py`, which imports `middleware.py` back.

### Performance problems
- Memory leak: `_connection_cache` in `database.py` grows unbounded,
  connections never closed. `LiveClock` in `App.jsx` leaks a `setInterval`
  with no cleanup in `useEffect`.
- Inefficient loop: nested loop over `discounts` inside the per-order loop
  in `calculate_order_totals` (O(n*m) instead of a dict lookup).
- N+1 queries: `get_orders_with_items` issues two queries per order in a
  loop instead of a single batched query.

### Dependency issues
- `backend/requirements.txt`: outdated/vulnerable pins (fastapi 0.68.0,
  pyjwt 1.7.1, pyyaml 5.3, urllib3 1.24.1, etc).
- `frontend/package.json`: outdated/vulnerable pins (react 16.13.1,
  axios 0.19.0, lodash 4.17.11, jquery 3.4.0).

### Tests included for the validation pipeline
`tests/test_bugs.py` has one passing control test, two tests designed to
fail/raise because of the planted bugs above, and one test with a
deliberately wrong assertion — useful for confirming your Validation
Agent's pytest integration actually surfaces failures rather than always
reporting green.
