import sys
sys.path.insert(0, '/home/tony/Documents/code/Projects/microservice')

from concurrent import futures
import grpc
import threading
import uuid
import time

from proto.video_processor_pb2 import ConvertRequest, ConvertResponse, StatusRequest, StatusResponse
import proto.video_processor_pb2_grpc

class VideoProcessorServicer(proto.video_processor_pb2_grpc.VideoProcessorServicer):
    def __init__(self):
        self.jobs = {}

    def ConvertVideo(self, request, context):
        job_id = request.job_id or str(uuid.uuid4())
        self.jobs[job_id] = {'status': 'processing', 'video_data': request.video_data}
        
        thread = threading.Thread(target=self._mock_process_video, args=(job_id, request.format))
        thread.start()
        
        return ConvertResponse(job_id=job_id, status='processing', message='Video conversion started')

    def GetStatus(self, request, context):
        job = self.jobs.get(request.job_id)
        if job:
            return StatusResponse(job_id=request.job_id, status=job['status'], audio_url=job.get('audio_url', ''))
        return StatusResponse(job_id=request.job_id, status='not_found', audio_url='')

    def _mock_process_video(self, job_id, format):
        time.sleep(2)
        self.jobs[job_id]['status'] = 'completed'
        self.jobs[job_id]['audio_url'] = f'/tmp/{job_id}.{format or "mp3"}'

server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
proto.video_processor_pb2_grpc.add_VideoProcessorServicer_to_server(VideoProcessorServicer(), server)
server.add_insecure_port('[::]:50051')
server.start()
print('Video Processor started on port 50051')
print('PID:', __import__('os').getpid())

import atexit
atexit.register(lambda: server.stop(0))