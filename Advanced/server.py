import matplotlib.pyplot as plt
import random
import pickle
import socket
from matplotlib.animation import FuncAnimation
from environment import Environment
from threading import Thread
from threading import Lock
from plot import PlotProcess
from multiprocessing import Process, Queue
"""
1) wait for a new connection
2) create a thread to manage the connection
3) select an id, a start_position and send all to the client
4) get the trajectory
5) if all resources are free send 'Move', otherwise 'Wait'
6) wait for the single resources to free
7) close the connection and delete the car
"""

lock = Lock()
env = Environment()
plot = PlotProcess()
conns = dict()
car_queue = []

def manage_car(conn):
  print("Thread started")
  id, start_point = env.initialize_car()
  conn.sendall(pickle.dumps(id))
  conn.sendall(pickle.dumps(start_point))

  buf = conn.recv(4096)
  buf += conn.recv(4096)
  car = pickle.loads(buf)
  print(id, start_point, car)
  env.add_car(car)
  conns[id] = conn
  car_queue.append(car)
  print(car_queue)

  position = pickle.loads(conn.recv(1024)) #start moving
  while car._current_position != car._objective:
    car.move_ahead()
    env.free_pos(car)
    print("Car: ", car._id)
    print(env._env)
    position = pickle.loads(conn.recv(1024))
  conns.pop(id)
  env.free_car(car)
  conn.close()

def manage():
  remove_car = []
  while True:
    for remove_c in remove_car:
      car_queue.remove(remove_c)
    remove_car.clear()

    for car in car_queue:
      if env.isfree(car._trajectory):
        env.reserve_traj(car._id, car._trajectory)
        print(env._env)
        conns[car._id].sendall('Move'.encode('utf-8'))
        remove_car.append(car)
      else:
        conns[car._id].sendall('Wait'.encode('utf-8'))

if __name__ == '__main__':
  HOST = '127.0.0.1'
  PORT = 8888 
  
  queue = Queue()
  p = Process(target=plot.initialize_plot, args=(queue,))
  p.start()
  env.add_queue(queue)
  manager = Thread(target=manage)
  manager.start()

  with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen(10)
    while(True):
      conn, addr = s.accept()

      x = Thread(target=manage_car, args=(conn,))
      x.start()