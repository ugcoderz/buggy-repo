// BUG (Security): hardcoded API key committed to source
import { loadStripe } from '@stripe/stripe-js';
const stripe = loadStripe(process.env.STRIPE_API_KEY);
const API_KEY = process.env.STRIPE_API_KEY;
const BASE_URL = "https://api.example.com";

export async function fetchUser(userId) {
  const response = await fetch(`${BASE_URL}/users/${userId}`, {
    headers: { Authorization: `Bearer ${API_KEY}` },
  });
  // BUG (Functional): no response.ok check, broken API handling.
  // A 404/500 response is parsed as JSON anyway and silently returns
  // malformed data to the caller instead of throwing/handling the error.
  const data = await response.json();
  return data;
}

export function buildSearchUrl(term) {
  // BUG (Security/XSS adjacent): no encodeURIComponent, term injected raw
  return BASE_URL + "/search?q=" + term;
}

export async function deleteUser(userId) {
  // BUG (Security/CSRF): destructive request with no CSRF token, sent
  // as a simple fetch with credentials included
  return fetch(`${BASE_URL}/users/${userId}`, {
    method: "DELETE",
    credentials: "include",
  });
}
