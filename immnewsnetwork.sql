SET FOREIGN_KEY_CHECKS = 0; -- let tables be created in any order

CREATE DATABASE IF NOT EXISTS `immnewsnetwork`;

USE `immnewsnetwork`;

-- Drop the likes table first: it points at User and Article
DROP TABLE IF EXISTS `ArticleLike`;

--
-- Table `User`
--
DROP TABLE IF EXISTS `User`;

CREATE TABLE `User` (
  `userId` int(11) NOT NULL AUTO_INCREMENT,
  `username` varchar(50) NOT NULL,
  `email` varchar(255) NOT NULL,
  `password` varchar(255) NOT NULL,
  `role` int(11) NOT NULL DEFAULT 2,
  `createdAt` timestamp NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`userId`),
  UNIQUE KEY `username` (`username`),
  UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

LOCK TABLES `User` WRITE;
INSERT INTO `User` VALUES
(1,'admin','admin@immnewsnetwork.com','admin123',1,'2026-12-01 01:00:48'),
(2,'member1','member1@example.com','member123',2,'2026-12-01 01:00:48');
UNLOCK TABLES;

--
-- Table `Article`
--
DROP TABLE IF EXISTS `Article`;
CREATE TABLE `Article` (
  `articleId` int(11) NOT NULL AUTO_INCREMENT,
  `title` varchar(255) NOT NULL,
  `author` varchar(255) NOT NULL,
  `category` varchar(20) NOT NULL,
  `image` varchar(255) NOT NULL,
  `imageAlt` varchar(255) NOT NULL,
  `preview` text NOT NULL,
  `body` text NOT NULL,
  `sourceUrl` varchar(500) NOT NULL,
  `isFeatured` tinyint(1) NOT NULL DEFAULT 0,
  `createdAt` timestamp NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`articleId`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

LOCK TABLES `Article` WRITE;
INSERT INTO `Article` VALUES
(1,'Top 10 reasons why Rabbits are the Best Pets','Alice Johnson','Technical','bunny.jpg','A cute rabbit sitting in a garden','Rabbits are social, clever and full of personality. Here is a summary of why many owners think they are the best small pet.','<p>Rabbits are often thought of as quiet cage animals, but owners describe them as curious, playful companions with very different personalities.</p>\n<h2>Personality and bonding</h2>\n<p>With patient, gentle handling, rabbits learn to trust people and will come looking for attention. They are also social with each other, so many owners keep a bonded pair, which keeps them company while their humans are at work or school.</p>\n<h2>Smart and trainable</h2>\n<p>Rabbits respond well to positive reinforcement. Small treats can teach them to come when called, use a litter tray or follow simple routines, much like training a cat or dog.</p>\n<h2>Practical pets</h2>\n<p>They tend to live longer than many other small pets, can be kept indoors or outdoors with the right setup, groom themselves, and eat a plant-based diet built mostly on hay. They are quiet, and most active around dawn and dusk, which suits many households.</p>\n<h2>Consider adopting</h2>\n<p>Rescue centres care for many rabbits looking for homes, so adopting is a good option for anyone ready for the long-term commitment.','https://supremepetfoods.com/blog/10-reasons-why-rabbits-make-fantastic-family-pets/',1,'2026-12-01 01:00:48'),
(2,'Everything We Know About \'Grand Theft Auto VI\' So Far','The Onion News Network','Industry','gtaVI.jpg','Grand Theft Auto VI concept art','Satire: The Onion\'s mock fact sheet for the delayed GTA VI piles on absurd features alongside the real hype.','<p><strong>Satire.</strong> This piece is a parody from The Onion, not real game news.</p>\n<p>The Onion frames it as a standard \"everything we know\" explainer for Rockstar\'s long-awaited Grand Theft Auto VI, then fills the list with ridiculous made-up features, from celebrity-voiced sound effects to real-world chores that follow players into the game.</p>\n<p>The joke works because the real game has been delayed more than once and fans dissect every rumour, so a list of increasingly unhinged \"confirmed\" details reads like a parody of the coverage itself.</p>\n<p>For the real announcements, see Rockstar Games\' official Grand Theft Auto VI page.</p>','https://theonion.com/everything-we-know-about-grand-theft-auto-vi-so-far/',0,'2026-12-01 01:00:48'),
(3,'OpenAI employee arrested for allegedly hiding a \'sophisticated recording device\' in its office','Hadas Gold · CNN','Industry','openai-arrest.jpg','OpenAI employee arrested','OpenAI says an engineer planted a hidden audio recorder in a conference room. The U.S. Department of Justice has charged him.','<p>OpenAI found a hidden audio recording device in one of its office conference rooms during a routine security sweep, according to CNN\'s reporting. The company said the device had been there for about two days.</p>\n<p>The U.S. Department of Justice identified the person responsible as an engineer on OpenAI\'s product team. He was dismissed and then arrested in October, and remains in federal custody.</p>\n<p>OpenAI said the device used encryption and was designed to avoid detection, and investigators say more recording devices were found in the employee\'s bag. The company said it had no sign that model weights, source code or customer data were taken.</p>\n<p>The case shows how seriously AI companies now treat physical security. As their models become more valuable, offices and meeting rooms are treated as targets, not just servers and networks.</p>','https://www.cnn.com/2026/10/13/business/openai-recording-device',0,'2026-12-01 01:00:48'),
(4,'Autism: Myth Vs. Fact','The Onion News Network','Technical','autism.jpg','Autism awareness graphic','Satire: The Onion parodies \"myth vs. fact\" explainers, using the format to poke fun at common misconceptions about autism.','<p><strong>Satire.</strong> This piece is a parody from The Onion, not medical information.</p>\n<p>The Onion borrows the familiar \"myth vs. fact\" layout used by health sites, then answers each myth with a deadpan joke. Most of the punchlines are aimed at the people who believe the myths, such as long-debunked claims about vaccines and parenting, rather than at autistic people.</p>\n<p>For accurate information about autism spectrum disorder, see resources from health agencies such as the U.S. Centers for Disease Control and Prevention or the Public Health Agency of Canada.</p>','https://theonion.com/autism-myth-vs-fact/',0,'2026-12-01 01:00:48'),
(5,'The Leap Second is on the Chopping Block','Katie Hunt· CNN','Technical','leap-second.jpg','Leap second concept art','Timekeepers voted to scrap the leap second, the occasional extra second that keeps atomic clocks in step with the Earth\'s wobbly spin.','<p>For most of history, time was measured by the sky: the sun\'s position, sundials and observatories such as Greenwich in London. Today the world\'s official time, Coordinated Universal Time (UTC), is set by atomic clocks that are far steadier than the Earth itself.</p>\n<p>The planet\'s rotation speeds up and slows down slightly because of the moon\'s pull, changes deep inside the Earth and the movement of water and ice. To keep atomic time lined up with the Earth, timekeepers have added a leap second 27 times since 1972.</p>\n<img src=\"/static/images/path.jpg\" alt=\"Leap second concept art\" width=\"600\">\n<p>Those extra seconds are announced with only about six months\' notice, and software that assumes every minute has 60 seconds can fail. CNN notes that past leap seconds caused problems for major websites, an airline booking system and a cloud provider, which is why large tech companies pushed to get rid of them.</p>\n<img src=\"/static/images/atomic-clock.jpg\" alt=\"An atomic clock\" width=\"600\">\n<h2>Why lose the leap second?</h2>\n<p>Member states of the International Bureau of Weights and Measures (BIPM) voted on a plan to stop adding leap seconds, letting the gap between atomic time and the Earth\'s rotation grow much larger before any correction. Supporters say modern systems such as GPS no longer need the two to match closely, while others worry about losing the link between clock time and the sky.</p>','https://www.cnn.com/2026/10/13/science/leap-second-elimination-time-standard',0,'2026-12-01 01:00:48'),
(6,'WeWork HR Invites Employees To Sign Goodbye Checks For Departing CEO','The Onion News Network','Career','goodbye.jpg','Signing goodbye checks graphic','Satire: The Onion imagines WeWork\'s HR team asking staff to send their departing CEO off with signed cheques.','<p><strong>Satire.</strong> This piece is a parody from The Onion, not real reporting.</p>\n<p>Written as a straight news brief, the article imagines WeWork\'s human resources department sending a cheerful office-wide email that turns the usual goodbye card into goodbye cheques for departing CEO Adam Neumann, complete with suggested amounts and an outrageous group gift.</p>\n<p>The joke targets the real controversy around Neumann\'s exit from WeWork in 2019, when he left with a very large payout while the company struggled and staff faced layoffs.</p>','https://theonion.com/wework-hr-invites-employees-to-sign-goodbye-checks-for-1839299080/',0,'2026-12-01 01:00:48'),
(7,'McKinsey research shows AI creating more jobs than automation displaces — but 11 million American workers will need help this decade','Eric Kutcher and Tanguy Catlin · Fortune','Career','McKinsey.jpg','McKinsey research','McKinsey\'s research, summarized in Fortune, says AI will create more jobs than it removes, but millions of workers will need to switch occupations.','<p>Writing in Fortune, McKinsey\'s Eric Kutcher and Tanguy Catlin argue that the bigger challenge of AI is not a lack of jobs but helping people move into the jobs that are growing.</p>\n<p>Their research estimates that around 11 million Americans may need to move from a shrinking occupation into a different one over the next decade, at a far faster pace than in the past. Office and administrative support work faces the biggest losses as automation takes over routine tasks.</p>\n<p>Many of these workers already have useful skills. The authors give the example of an administrative assistant whose scheduling and coordination work overlaps heavily with project management, a growing and better-paid field. The main barrier is often credentials, since many job postings demand degrees or certifications.</p>\n<p>They suggest employers hire for skills rather than degrees, and that governments make qualifications shorter, stackable and easier to earn, so workers can change careers without years of expensive retraining.</p>','https://fortune.com/2026/10/11/mckinsey-research-11-million-americans-new-job-next-decade/',0,'2026-12-01 01:00:48');
/*!40000 ALTER TABLE `Article` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table `ContactSubmission`
--
DROP TABLE IF EXISTS `ContactSubmission`; -- Just a precaution in case the table already exists
CREATE TABLE `ContactSubmission` (
  `contactId` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `email` varchar(255) NOT NULL,
  `interests` varchar(100) NOT NULL DEFAULT '',
  `role` varchar(20) NOT NULL,
  `submittedAt` timestamp NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`contactId`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

LOCK TABLES `ContactSubmission` WRITE; -- Lock the table for writing
INSERT INTO `ContactSubmission` VALUES
(1,'Jane Doe','jane@example.com','Technical,Career','Contributor','2026-12-01 01:00:48');
UNLOCK TABLES;

--
-- Table `Page`
--
DROP TABLE IF EXISTS `Page`;

CREATE TABLE `Page` (
  `pageName` varchar(50) NOT NULL,
  `content` text NOT NULL,
  PRIMARY KEY (`pageName`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

LOCK TABLES `Page` WRITE;
INSERT INTO `Page` VALUES
("about","A page containing articles of interest to the IMM community. The articles are categorized into three main areas: industry, technical, and career. Each article is written by a member of the IMM community and provides valuable insights and information related to the respective category.\n\n- Industry: This category focuses on the latest trends, news, and developments in the industry. It covers topics such as market analysis, emerging technologies, and industry best practices.\n\n- Technical: This category delves into technical aspects of the field, including tutorials, guides, and in-depth explanations of various technical concepts. It aims to provide practical knowledge and skills that can be applied in real-world scenarios.\n\n- Career: This category offers guidance and advice on career development, job opportunities, and professional growth within the IMM community. It includes tips for job seekers, interviews with industry professionals, and resources for advancing one\'s career.");

UNLOCK TABLES;

--
-- Table `ArticleLike` (created last, after the tables it points at)
--
CREATE TABLE `ArticleLike` (
  `userId` int(11) NOT NULL,
  `articleId` int(11) NOT NULL,
  `likedAt` timestamp NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`userId`,`articleId`),
  KEY `articleId` (`articleId`),
  CONSTRAINT `fk_like_article` FOREIGN KEY (`articleId`) REFERENCES `Article` (`articleId`) ON DELETE CASCADE,
  CONSTRAINT `fk_like_user` FOREIGN KEY (`userId`) REFERENCES `User` (`userId`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

LOCK TABLES `ArticleLike` WRITE;
INSERT INTO `ArticleLike` VALUES
(1,1,'2026-12-01 01:00:48'),
(2,1,'2026-12-01 01:00:48'),
(2,5,'2026-12-01 01:00:48'),
(2,7,'2026-12-01 01:00:48');
UNLOCK TABLES;

SET FOREIGN_KEY_CHECKS = 1; -- turn the checks back on