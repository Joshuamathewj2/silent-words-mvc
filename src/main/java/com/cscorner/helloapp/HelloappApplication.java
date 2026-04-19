package com.cscorner.helloapp;

import com.cscorner.helloapp.model.User;
import com.cscorner.helloapp.repository.UserRepository;
import org.springframework.boot.CommandLineRunner;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;

@SpringBootApplication
public class HelloappApplication {

	public static void main(String[] args) {
		SpringApplication.run(HelloappApplication.class, args);
	}

	@Bean
	public CommandLineRunner seedData(UserRepository userRepository) {
		return args -> {
			if (userRepository.count() == 0) {
				userRepository.save(new User("admin", "admin"));
				System.out.println("Default user 'admin' created with password 'admin'");
			}
		};
	}

}
