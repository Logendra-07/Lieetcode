import heapq
from collections import defaultdict

class Twitter:

    def __init__(self):
        self.time = 0
        self.tweets = defaultdict(list)      
        self.following = defaultdict(set)   

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId: int) -> list[int]:
        feed = []
        max_heap = []
        
        users = self.following[userId] | {userId}
        
        for u in users:
            if self.tweets[u]:
                idx = len(self.tweets[u]) - 1
                time, tweet_id = self.tweets[u][idx]
                heapq.heappush(max_heap, (-time, tweet_id, u, idx - 1))
                
        while max_heap and len(feed) < 10:
            neg_time, tweet_id, u, next_idx = heapq.heappop(max_heap)
            feed.append(tweet_id)
            
            if next_idx >= 0:
                time, next_tweet_id = self.tweets[u][next_idx]
                heapq.heappush(max_heap, (-time, next_tweet_id, u, next_idx - 1))
                
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)