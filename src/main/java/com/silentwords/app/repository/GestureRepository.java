package com.silentwords.app.repository;

import com.silentwords.app.model.GestureData;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface GestureRepository extends JpaRepository<GestureData, Long> {
}
