import socket
import sys
import pickle
import time
from car import Car

"""
1) connection
2) get an id, a start point, and a copy of the environment
3) define a finish point
4) propose a trajectory
5) wait accept
6) move
7) close connection
"""

if __name__ == '__main__':
    HOST = 'localhost'
    PORT = 7777

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        id = pickle.loads(s.recv(1024))
        start_point = pickle.loads(s.recv(1024))
        #env = pickle.loads(s.recv(4096))
        car = Car(id=id, start_point=start_point)
        print(car)
        s.sendall(pickle.dumps(car))

        action = s.recv(1024).decode('utf-8')
        while action != 'Move':
            #print(action)
            action = s.recv(1024).decode('utf-8')
        
        print("car moves: ", id)
        #The car can move, it has the mutual access to the point it has to cross
        speed = 2 #2s
        while car._current_position != car._objective:
            time.sleep(speed)
            car.move_ahead()
            s.sendall(pickle.dumps(car._prec_position)) #free the old position

        s.sendall(pickle.dumps(car._current_position)) #free the last position
        time.sleep(4)
        s.close()