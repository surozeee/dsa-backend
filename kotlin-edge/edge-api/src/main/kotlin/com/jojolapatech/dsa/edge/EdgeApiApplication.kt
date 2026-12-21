package com.jojolapatech.dsa.edge

import org.springframework.boot.autoconfigure.SpringBootApplication
import org.springframework.boot.runApplication
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RestController

@SpringBootApplication
class EdgeApiApplication

fun main(args: Array<String>) {
    runApplication<EdgeApiApplication>(*args)
}

@RestController
class InternalHealthController {
    @GetMapping("/internal/health")
    fun health() = mapOf("status" to "ok", "service" to "dsa-kotlin-edge")
}