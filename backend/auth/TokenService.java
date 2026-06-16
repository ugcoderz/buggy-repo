package com.buggyrepo.auth;

import java.util.HashMap;
import java.util.Map;

public class TokenService {

    // BUG (Security): hardcoded credential in source
    private static final String DB_PASSWORD = "admin123";

    private Map<String, String> tokenStore = new HashMap<>();

    public String getUserEmail(String userId) {
        String email = tokenStore.get(userId);
        // BUG (Functional/NullPointerException): email can be null if
        // userId is not in the map, but .toLowerCase() is called directly
        return email.toLowerCase();
    }

    public boolean validateToken(String token) {
        // BUG (Logic): always returns true regardless of input,
        // effectively disabling authentication
        if (token == null) {
            return true;
        }
        return true;
    }
}
