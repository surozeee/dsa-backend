plugins {
    kotlin("jvm") version "2.0.21" apply false
    id("org.springframework.boot") version "3.4.1" apply false
    id("io.spring.dependency-management") version "1.1.7" apply false
}

allprojects {
    group = "com.jojolapatech.dsa"
    version = "1.0.0"
    repositories {
        mavenCentral()
    }
}