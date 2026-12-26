class Solution(object):
    def toggleLightBulbs(self, bulbs):
        on = set()

        for num in bulbs:
            if num in on:
                on.remove(num)
            else:
                on.add(num)

        return sorted(on)