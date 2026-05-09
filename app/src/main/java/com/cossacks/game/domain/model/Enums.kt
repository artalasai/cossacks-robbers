package com.cossacks.game.domain.model

enum class Team { COSSACKS, ROBBERS, SPECTATOR }
enum class GameStatus { CREATED, IN_PROGRESS, FINISHED, CANCELLED }
enum class GameMode { STANDARD, CAPTURE_THE_FLAG }
enum class CaptureStatus { INITIATED, CONFIRMED, ESCAPED }
enum class TortureStatus { ACTIVE, COMPLETED, FAILED }
enum class PlayerStatus { ALIVE, CAPTURED, ESCAPED }
