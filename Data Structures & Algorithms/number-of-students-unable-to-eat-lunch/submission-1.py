class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        # frequency count 
        # dict = Counter(students)
        dict = {}
        for student in students:
            if student in dict:
                dict[student] = dict[student] + 1
            else:
                dict[student] = 1
        res = len(students)
        for sandwich in sandwiches:
            if not sandwich in dict or dict[sandwich] == 0:
                return res
            else:
                dict[sandwich] = dict[sandwich] - 1 
                res -= 1
        return res 
        
