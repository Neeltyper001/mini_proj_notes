from flask import jsonify



class ApiResponse:

    def __init__(self,message):
        self.message = message
    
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

    print(True if len(data) == len(not_lists) else False)
    