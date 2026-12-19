class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        # queue
        q = deque(students)
        for sandwich in sandwiches:
            cnt = 0
            while cnt < len(q) and q[0] != sandwich:
                cnt += 1
                student = q.popleft()
                q.append(student)
            if q[0] == sandwich:
                q.popleft()
            else: 
                break
        return len(q)