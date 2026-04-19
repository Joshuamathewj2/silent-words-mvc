package com.cscorner.helloapp.service;

import org.springframework.http.HttpEntity;
import org.springframework.http.HttpHeaders;
import org.springframework.http.HttpMethod;
import org.springframework.http.ResponseEntity;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestTemplate;
import jakarta.servlet.http.HttpServletRequest;

@Service
public class ProxyService {

    private final RestTemplate restTemplate = new RestTemplate();
    private final String BACKEND_URL = "http://localhost:5000";

    public ResponseEntity<Object> forwardRequest(HttpServletRequest request, Object body) {
        String path = request.getRequestURI().replace("/api", "");
        String url = BACKEND_URL + path;
        
        HttpMethod method = HttpMethod.valueOf(request.getMethod());
        HttpHeaders headers = new HttpHeaders();
        request.getHeaderNames().asIterator().forEachRemaining(headerName -> {
            headers.add(headerName, request.getHeader(headerName));
        });

        HttpEntity<Object> entity = new HttpEntity<>(body, headers);
        return restTemplate.exchange(url, method, entity, Object.class);
    }
}
