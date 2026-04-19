$base = "c:\silentWords_MVC\src\main\java\com\silentwords\app"
$resources = "c:\silentWords_MVC\src\main\resources"
New-Item -ItemType Directory -Force -Path "$base\config", "$base\controller", "$base\model", "$base\repository", "$base\service", "$resources\static\css", "$resources\static\js", "$resources\static\images", "$resources\templates"

@"
package com.silentwords.app;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class SilentWordsApplication {
    public static void main(String[] args) {
        SpringApplication.run(SilentWordsApplication.class, args);
    }
}
"@ | Out-File -FilePath "$base\SilentWordsApplication.java" -Encoding utf8

@"
package com.silentwords.app.config;

import org.springframework.context.annotation.Configuration;

@Configuration
public class DatabaseInitializer {
    // Placeholder for database initialization configuration
}
"@ | Out-File -FilePath "$base\config\DatabaseInitializer.java" -Encoding utf8

@"
package com.silentwords.app.model;

import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.Table;

@Entity
@Table(name = `"users`")
public class User {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    // Method placeholders
}
"@ | Out-File -FilePath "$base\model\User.java" -Encoding utf8

@"
package com.silentwords.app.model;

import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;

@Entity
public class GestureData {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    // Method placeholders
}
"@ | Out-File -FilePath "$base\model\GestureData.java" -Encoding utf8

@"
package com.silentwords.app.model;

import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;

@Entity
public class ChatMessage {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    // Method placeholders
}
"@ | Out-File -FilePath "$base\model\ChatMessage.java" -Encoding utf8

@"
package com.silentwords.app.model;

import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;

@Entity
public class Session {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    // Method placeholders
}
"@ | Out-File -FilePath "$base\model\Session.java" -Encoding utf8

@"
package com.silentwords.app.repository;

import com.silentwords.app.model.User;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface UserRepository extends JpaRepository<User, Long> {
}
"@ | Out-File -FilePath "$base\repository\UserRepository.java" -Encoding utf8

@"
package com.silentwords.app.repository;

import com.silentwords.app.model.GestureData;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface GestureRepository extends JpaRepository<GestureData, Long> {
}
"@ | Out-File -FilePath "$base\repository\GestureRepository.java" -Encoding utf8

@"
package com.silentwords.app.repository;

import com.silentwords.app.model.ChatMessage;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface ChatRepository extends JpaRepository<ChatMessage, Long> {
}
"@ | Out-File -FilePath "$base\repository\ChatRepository.java" -Encoding utf8

@"
package com.silentwords.app.service;

import org.springframework.stereotype.Service;

@Service
public class AuthService {
    public void authenticateUser() {}
    public void registerUser() {}
}
"@ | Out-File -FilePath "$base\service\AuthService.java" -Encoding utf8

@"
package com.silentwords.app.service;

import org.springframework.stereotype.Service;

@Service
public class GestureService {
    public void processGesture() {}
}
"@ | Out-File -FilePath "$base\service\GestureService.java" -Encoding utf8

@"
package com.silentwords.app.service;

import org.springframework.stereotype.Service;

@Service
public class ChatService {
    public void handleIncomingMessage() {}
}
"@ | Out-File -FilePath "$base\service\ChatService.java" -Encoding utf8

@"
package com.silentwords.app.service;

import org.springframework.stereotype.Service;

@Service
public class DashboardService {
    public void generateDashboardData() {}
}
"@ | Out-File -FilePath "$base\service\DashboardService.java" -Encoding utf8

@"
package com.silentwords.app.controller;

import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/auth")
public class AuthController {
    
    @PostMapping("/login")
    public void login() {}

    @PostMapping("/register")
    public void register() {}
}
"@ | Out-File -FilePath "$base\controller\AuthController.java" -Encoding utf8

@"
package com.silentwords.app.controller;

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;

@Controller
public class DashboardController {
    
    @GetMapping("/dashboard")
    public String dashboard() {
        return `"dashboard`";
    }
}
"@ | Out-File -FilePath "$base\controller\DashboardController.java" -Encoding utf8

@"
package com.silentwords.app.controller;

import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/gestures")
public class GestureController {
    
    @PostMapping("/detect")
    public void detectGesture() {}
}
"@ | Out-File -FilePath "$base\controller\GestureController.java" -Encoding utf8

@"
package com.silentwords.app.controller;

import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/chat")
public class ChatController {
    
    @PostMapping("/send")
    public void sendMessage() {}
}
"@ | Out-File -FilePath "$base\controller\ChatController.java" -Encoding utf8

@"
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Login</title>
</head>
<body>
    <h1>Login</h1>
</body>
</html>
"@ | Out-File -FilePath "$resources\templates\login.html" -Encoding utf8

@"
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Dashboard</title>
</head>
<body>
    <h1>Dashboard</h1>
</body>
</html>
"@ | Out-File -FilePath "$resources\templates\dashboard.html" -Encoding utf8

@"
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Gesture Detection</title>
</head>
<body>
    <h1>Gesture Detection</h1>
</body>
</html>
"@ | Out-File -FilePath "$resources\templates\gesture.html" -Encoding utf8

@"
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Chat</title>
</head>
<body>
    <h1>Chat UI</h1>
</body>
</html>
"@ | Out-File -FilePath "$resources\templates\chat.html" -Encoding utf8

@"
server.port=8080
spring.datasource.url=jdbc:h2:mem:silentwords
spring.datasource.driverClassName=org.h2.Driver
spring.jpa.hibernate.ddl-auto=update
"@ | Out-File -FilePath "$resources\application.properties" -Encoding utf8
