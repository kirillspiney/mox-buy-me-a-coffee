# pragma version 0.4.1
#license MIT

DECIMALS: immutable(uint8)

latestAnswer: public(int256)
latestTimestamp: public(uint256)
latestRound: public(uint256)

getAnswer: public(HashMap[uint256, int256])
getTimestamp: public(HashMap[uint256, uint256])
getStartedAt: public(HashMap[uint256, uint256])

supply: uint256
decimals: uint256
version: public(constant(uint256)) = 4

@deploy
def __init__(decimals: uint8, initialAnswer: int256):
    DECIMALS = decimals
    self.updateAnswer(initialAnswer)

@internal
def updateAnswer(answer: int256):
    self.latestAnswer = answer
    self.latestTimestamp = block.timestamp
    self.latestRound = self.latestRound + 1
    self.getAnswer[self.latestRound] = answer
    self.getTimestamp[self.latestRound] = block.timestamp
    self.getStartedAt[self.latestRound] = block.timestamp

@external
def updateRoundData(
    _roundId: uint256, answer: int256, timestamp: uint256, startedAt: uint256
):
    self.latestRound = _roundId
    self.latestAnswer = answer
    self.latestTimestamp = timestamp
    self.getAnswer[self.latestRound] = answer
    self.getTimestamp[self.latestRound] = timestamp
    self.getStartedAt[self.latestRound] = startedAt

@external
@view
def getRoundData(roundId: uint256) -> (uint256, int256, uint256, uint256, uint256):
    return (
        roundId,
        self.getAnswer[roundId],
        self.getStartedAt[roundId],
        self.getTimestamp[roundId],
        roundId,
    )

@external
@view
def latestRoundData() -> (uint256, int256, uint256, uint256, uint256):
    return (
        self.latestRound,
        self.getAnswer[self.latestRound],
        self.getStartedAt[self.latestRound],
        self.getTimestamp[self.latestRound],
        self.latestRound,
    )
