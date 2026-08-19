plugins {
    id("java")
    id("org.jetbrains.intellij.platform") version "2.0.0"
}

group = "com.github.wastongura"
version = "1.0.2"

repositories {
    mavenCentral()
    intellijPlatform {
        defaultRepositories()
    }
}

dependencies {
    intellijPlatform {
        pycharmCommunity("2024.1")
    }
}

intellijPlatform {
    pluginConfiguration {
        id = "com.github.wastongura.homura.theme"
        name = "Akemi Homura Theme"
        version = "1.0.2"
        vendor {
            name = "WastonGura"
            email = "jikerplus@gmail.com"
            url = "https://github.com/WastonGura/homura-theme"
        }
        description = """
            <h1>Akemi Homura Theme</h1>
            <p>A sophisticated, aesthetic dark theme inspired by <b>Akemi Homura</b> from <i>Puella Magi Madoka Magica</i>.</p>
        """.trimIndent()
    }
}
