from flask import jsonify



class ApiResponse:

    def __init__(self,message,payload = None):
        self.message = message
        self.payload = payload
    
class ApiError(Exception):  

    def __init__(self,message,status_code):
        super().__init__(message)
        self.status_code = status_code

def return_response(message):
    return ApiResponse(message).__dict__


if __name__ == "__main__":

    error = ApiError("hwody",500)
    print(type(error))
    print(type(str(error)))

    print(not " ".strip())
    sher = " "
    print(not sher.strip())
    data = {
        "name": None,
        "class": None,
        "trip": None,
        "core": None        
    }
    print(f"Dict lenght: {len(data)}")
    not_lists = []
    for each in data.values():
        if not each:
            not_lists.append(each)

    a = True
    b = True
    c = True

    if a and b and c:
        print("Yes all")

    else:
        print("Not all")
    