class Solution:
    def canFinish(self, num_courses: int, prerequisites: List[List[int]]) -> bool:
        courses_hash = {i:[] for i in range(num_courses)}

        for course, prereq in prerequisites:
            courses_hash[course].append(prereq)


        visited = set()

        def dfs(course: int) -> bool:
            # loop detected
            if course in visited:
                return False

            # no more prereq for this
            if courses_hash[course] == []:
                return True


            visited.add(course)
            for prereq in courses_hash[course]:
                if not dfs(prereq):
                    return False
            visited.remove(course)

            # all prereq visited set it to []
            courses_hash[course] = []
            return True

        for course, _ in prerequisites:
            # see if there is a loop
            if not dfs(course):
                return False


        return True

        


