class Twitter:

    def __init__(self):
        self.follow_hash = {}
        self.tweets = []
        self.timestamp = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets.append((self.timestamp, userId, tweetId))
        self.timestamp += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []
        userTweets = []
        for i in range(len(self.tweets)):
            if self.tweets[i][1] == userId or self.tweets[i][1] in self.follow_hash.get(userId, set()):
                heapq.heappush_max(heap, self.tweets[i])
        for i in range(10):
            if heap:
                tweet = heapq.heappop_max(heap)
                userTweets.append(tweet[2])
        return userTweets
    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.follow_hash:
            self.follow_hash[followerId] = {followerId, followeeId}
        else:
            self.follow_hash[followerId].add(followeeId)
    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.follow_hash:
            self.follow_hash[followerId].discard(followeeId)