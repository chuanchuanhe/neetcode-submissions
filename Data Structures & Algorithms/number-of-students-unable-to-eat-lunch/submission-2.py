class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        # frequency count using Counter
        cnt = Counter(students)
        res = len(students)

        for sandwich in sandwiches:
            if cnt[sandwich] > 0:
                res -= 1
                cnt[sandwich] -= 1
            else:
                break
        return res 