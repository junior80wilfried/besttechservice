-- Export MySQL pour un hébergement mutualisé
-- Importez ce fichier dans phpMyAdmin après avoir sélectionné
-- la base de donnees fournie par votre hebergeur.

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

CREATE TABLE IF NOT EXISTS `django_migrations` (
  `id` BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
  `app` VARCHAR(255) NOT NULL,
  `name` VARCHAR(255) NOT NULL,
  `applied` DATETIME(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `contact_contactrequest` (
  `id` BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
  `name` VARCHAR(150) NOT NULL,
  `company` VARCHAR(150) NOT NULL,
  `need` VARCHAR(20) NOT NULL,
  `course` VARCHAR(40) NOT NULL DEFAULT '',
  `email` VARCHAR(254) NOT NULL DEFAULT '',
  `phone` VARCHAR(30) NOT NULL DEFAULT '',
  `status` VARCHAR(20) NOT NULL DEFAULT 'new',
  `internal_note` LONGTEXT NOT NULL,
  `email_sent` TINYINT(1) NOT NULL DEFAULT 0,
  `ip_address` VARCHAR(39) NULL DEFAULT NULL,
  `user_agent` VARCHAR(255) NOT NULL DEFAULT '',
  `created_at` DATETIME(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO `django_migrations` (`app`, `name`, `applied`)
VALUES ('contact', '0001_initial', UTC_TIMESTAMP(6));

SET FOREIGN_KEY_CHECKS = 1;

-- Pour conserver les contraintes et les donnees existantes,
-- ajoutez les lignes INSERT ci-dessous avant cette fin de fichier.
