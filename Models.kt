package com.example.fitprogress

data class LoginRequest(val email: String, val password: String)
data class TokenResponse(val access_token: String, val token_type: String)

data class Workout(
    val id: String,
    val date: String,
    val type: String,
    val notes: String?,
    val rpe: Int?
)