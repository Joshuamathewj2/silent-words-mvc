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
