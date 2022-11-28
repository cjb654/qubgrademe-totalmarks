from flask import Flask, request, jsonify
from flask import Response
import json
import totalmarks

app = Flask(__name__)

@app.route('/')
def get_total_marks():
    output = {
        "error": "False",
        "modules": "",
        "marks": "",
        "total_marks": ""
    }

    module_1 = request.args.get('module_1')
    module_2 = request.args.get('module_2')
    module_3 = request.args.get('module_3')
    module_4 = request.args.get('module_4')
    module_5 = request.args.get('module_5') 

    mark_1 = request.args.get('mark_1')
    mark_2 = request.args.get('mark_2')
    mark_3 = request.args.get('mark_3')
    mark_4 = request.args.get('mark_4')
    mark_5 = request.args.get('mark_5')

    try: 
        module_marks = {module_1: int(mark_1), module_2: int(mark_2),
        module_3: int(mark_3), module_4: int(mark_4),
        module_5: int(mark_5)}
    except ValueError:
        r = "You must provide valid integers for the marks"
        response = Response(response=r, status=400)
        return response
    except TypeError:
        r = "You must provide all values"
        response = Response(response=r, status=400)
        return response
    except ConnectionRefusedError:
        r = "You must provide all values"
        response = Response(response=r, status=400)
        return response

    total_marks = totalmarks.get_total_marks(module_marks)
    
    output["marks"] = [mark_1, mark_2, mark_3, mark_4, mark_5]
    output["modules"] = [module_1, module_2, module_3, module_4, module_5]
    output["total_marks"] = "total_marks: " + str(total_marks) 
    
    reply = json.dumps(output)

    response = Response(response=reply, status=200, mimetype='application/json')
    response.headers["Content-Type"]="applciation/json"
    response.headers["Access-Control-Allow-Origin"]="*"

    return response

    if __name__ == "__main__":
        app.run(debug=True, host='0.0.0.0')