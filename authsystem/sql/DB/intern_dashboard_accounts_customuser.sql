-- MySQL dump 10.13  Distrib 8.0.42, for macos15 (arm64)
--
-- Host: localhost    Database: intern_dashboard
-- ------------------------------------------------------
-- Server version	9.3.0

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `accounts_customuser`
--

DROP TABLE IF EXISTS `accounts_customuser`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `accounts_customuser` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  `group` varchar(10) NOT NULL,
  `is_verified` tinyint(1) NOT NULL,
  `verification_token` varchar(128) DEFAULT NULL,
  `otp` varchar(6) DEFAULT NULL,
  `otp_created_at` datetime(6) DEFAULT NULL,
  `has_uploaded_document` tinyint(1) DEFAULT '0',
  `document_verified` tinyint(1) DEFAULT '0',
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `accounts_customuser`
--

LOCK TABLES `accounts_customuser` WRITE;
/*!40000 ALTER TABLE `accounts_customuser` DISABLE KEYS */;
INSERT INTO `accounts_customuser` VALUES (3,'pbkdf2_sha256$1000000$o3aB4sd6C3dnxaTxyd4E9B$tFE14U6/Wfn+m2G7WciEfo1pjT/r1kjiZRoSeGF05PQ=','2025-09-11 09:17:34.167358',0,'Aayush.19','','','aayush20032004@gmail.com',0,1,'2025-08-30 10:41:51.259138','SIG-2',0,NULL,NULL,NULL,1,0),(4,'pbkdf2_sha256$1000000$8OqetxXqcs9kRCsC5j3Dvx$oqv9bkUrO7dza8SmljhFQ3R8I2pftMlL0QKkjV/SoAc=','2025-09-03 08:12:36.406042',1,'admin','','','code.aayush.19@gmail.com',1,1,'2025-08-30 10:58:22.668043','SIG-1',0,NULL,NULL,NULL,1,0),(5,'pbkdf2_sha256$1000000$XHik6M8VhasbSWr6QDMWac$x4dUFT1yu3ZJKaNHy50Qb+U7uVvbqbP4utzX8GaOTEw=','2025-09-03 08:11:51.378524',0,'Aayush.20','','','aayush20032004@gmail.com',0,1,'2025-08-30 10:59:26.078316','SIG-1',0,NULL,NULL,NULL,1,1),(6,'pbkdf2_sha256$1000000$4j2tC1P7FQmvxPrHP5tQFR$qJWCX2fLkk3H8QFpE3WnSDSLHbOOBF5+L8YMJgRgSiY=','2025-09-03 06:02:26.493952',0,'Aayush.21','','','aayush20032004@gmail.com',0,1,'2025-08-30 11:00:37.334571','SIG-3',0,NULL,NULL,NULL,0,0);
/*!40000 ALTER TABLE `accounts_customuser` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-09-16 12:39:32
