package com.silentwords.app.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.CrossOrigin;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.io.File;
import java.util.Map;

@RestController
@RequestMapping("/api")
@CrossOrigin(origins = "*")
public class GestureController {

    @PostMapping("/launch-recognition")
    public ResponseEntity<Map<String, String>> launchRecognition() {
        try {
            String projectDir = System.getProperty("user.dir");
            String appDir = projectDir + File.separator + "Sign-Language-To-Text-Conversion-main";
            String pythonExe = appDir + File.separator + "venv" + File.separator + "Scripts" + File.separator + "python.exe";
            String appScript = appDir + File.separator + "Application.py";

            ProcessBuilder pb = new ProcessBuilder(pythonExe, appScript);
            pb.directory(new File(appDir));
            pb.redirectErrorStream(true);
            pb.start(); // fire and forget — app opens its own window

            return ResponseEntity.ok(Map.of("status", "launched"));
        } catch (Exception e) {
            return ResponseEntity.internalServerError()
                    .body(Map.of("status", "error", "message", e.getMessage()));
        }
    }
}
