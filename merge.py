numbers = [23,54,34,22,86]
start = 0
end = len(numbers) - 1

def merge(numbers,start,end,midpoint):
    empty = []
    index2 = start
    mid2 = midpoint+1
    while start <= midpoint and mid2 <= end:
        if numbers[index2] > numbers[mid2]:
            empty.append(numbers[mid2])
            mid2 = mid2 + 1
        else:
            empty.append(numbers[start])
            start = start + 1

        
    

def split(numbers, start, end):
    if start < end:
        midpoint = (start + end) // 2
        split(numbers,start,midpoint)
        split(numbers,(midpoint+1),end)


split(numbers,start,end)

def merge
