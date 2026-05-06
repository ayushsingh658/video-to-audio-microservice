from flask import Flask, request, jsonify
import grpc
import uuid
import sys
sys.path.insert(0, '/home/tony/Documents/code/Projects/microservice')

from proto.video_processor_pb2 import ConvertRequest, StatusRequest
import proto.video_processor_pb2_grpc

app = Flask(__name__)

def get_video_processor_channel():
    return grpc.insecure_channel('localhost:50051')

@app.route('/convert', methods=['POST'])
def convert_video():
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'Empty filename'}), 400
    
    video_data = file.read()
    format = request.form.get('format', 'mp3')
    job_id = str(uuid.uuid4())
    
    try:
        channel = get_video_processor_channel()
        stub = proto.video_processor_pb2_grpc.VideoProcessorStub(channel)
        
        convert_request = ConvertRequest(job_id=job_id, video_data=video_data, format=format)
        response = stub.ConvertVideo(convert_request, timeout=30)
        
        channel.close()
        
        return jsonify({
            'job_id': response.job_id,
            'status': response.status,
            'message': response.message
        }), 202
    except grpc.RpcError as e:
        return jsonify({'error': f'gRPC error: {e.details()}'}), 500

@app.route('/status/<job_id>', methods=['GET'])
def get_status(job_id):
    try:
        channel = get_video_processor_channel()
        stub = proto.video_processor_pb2_grpc.VideoProcessorStub(channel)
        
        status_request = StatusRequest(job_id=job_id)
        response = stub.GetStatus(status_request, timeout=30)
        
        channel.close()
        
        return jsonify({
            'job_id': response.job_id,
            'status': response.status,
            'audio_url': response.audio_url
        })
    except grpc.RpcError as e:
        return jsonify({'error': f'gRPC error: {e.details()}'}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)