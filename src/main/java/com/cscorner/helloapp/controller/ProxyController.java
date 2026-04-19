package com.cscorner.helloapp.controller;

import com.cscorner.helloapp.service.ProxyService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import jakarta.servlet.http.HttpServletRequest;

@RestController
public class ProxyController {

    @Autowired
    private ProxyService proxyService;

    @RequestMapping("/api/**")
    public ResponseEntity<Object> proxy(HttpServletRequest request, @RequestBody(required = false) Object body) {
        return proxyService.forwardRequest(request, body);
    }
}
