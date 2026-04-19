package com.cscorner.helloapp.controller;

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;

@Controller
public class AppController {

    @GetMapping({"/", "/login", "/dashboard"})
    public String forwardToFrontend() {
        // Forward to the React app's index.html
        return "forward:/index.html";
    }
}
