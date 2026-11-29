class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        prereqHash = {}

        for course, prereq in prerequisites:
            prereqHash.setdefault(course , [])
            prereqHash[course].append(prereq)


        processed = set()
        visititedForCourse = set()
        result = []

        def dfs(course:int)->List[int] | bool:
            if course in visititedForCourse:
                return False

            if course in processed:
                return True

            processed.add(course)
            visititedForCourse.add(course)

            for prereq in prereqHash.get(course, []):
                if not dfs(prereq):
                    return False

            visititedForCourse.remove(course)
            processed.add(course)
            result.append(course)

            return result

        result = []
        for course in range(numCourses):
            if not dfs(course):
                return []

        
        return result




        
        