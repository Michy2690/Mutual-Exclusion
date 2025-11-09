import numpy as np
import random
from matplotlib import image

"""
self._cross = image.imread('Immagini/street.jpg')
self._cross_indexes = [[3,3],[3,4],[3,5],[3,6],
                        [4,3],[4,4],[4,5],[4,6],
                        [5,3],[5,4],[5,5],[5,6],
                        [6,3],[6,4],[6,5],[6,6]]
self._leftside_topdown = image.imread('Immagini/street_top_left.jpg')
self._leftside_td_indexes = [[0,3],[0,5],
                              [1,3],[1,5],
                              [2,3],[2,5],
                              [7,3],[7,5],
                              [8,3],[8,5],
                              [9,3],[9,5]]
self._rightside_topdown = image.imread('Immagini/street_top_right.jpg')
self._rightside_td_indexes = [[0,4],[0,6],
                              [1,4],[1,6],
                              [2,4],[2,6],
                              [7,4],[7,6],
                              [8,4],[8,6],
                              [9,4],[9,6]]
self._leftside_rightleft = image.imread('Immagini/street_right_left.jpg')
self._leftside_rl_indexes = [[4,0],[6,0],
                              [4,1],[6,1],
                              [4,2],[6,2],
                              [4,7],[6,7],
                              [4,8],[6,8],
                              [4,9],[6,9]]
self._rightside_rightleft = image.imread('Immagini/street_right_right.jpg')
self._rightside_rl_indexes = [[3,0],[5,0],
                              [3,1],[5,1],
                              [3,2],[5,2],
                              [3,7],[5,7],
                              [3,8],[5,8],
                              [3,9],[5,9]]
self._tree = image.imread('Immagini/tree.jpg')
"""
class Environment():

  def __init__(self):
    self._rows = 10
    self._cols = 10
    self._env = np.ones((self._rows, self._cols), dtype=np.int64)
    self._tree_indexes = [[0,0],[0,1],[0,2],[0,7],[0,8],[0,9],
                          [1,0],[1,1],[1,2],[1,7],[1,8],[1,9],
                          [2,0],[2,1],[2,2],[2,7],[2,8],[2,9],
                          [7,0],[7,1],[7,2],[7,7],[7,8],[7,9],
                          [8,0],[8,1],[8,2],[8,7],[8,8],[8,9],
                          [9,0],[9,1],[9,2],[9,7],[9,8],[9,9]]
    
    self._available_start = [[0,3],[0,4],
                            [1,3],[1,4],
                            [2,3],[2,4],
                            [7,5],[7,6],
                            [8,5],[8,6],
                            [9,5],[9,6],
                            [5,0],[5,1],[5,2],
                            [6,0],[6,1],[6,2],
                            [3,7],[3,8],[3,9],
                            [4,7],[4,8],[4,9]]
    self._available_finish = [[0,5],[0,6],
                            [1,5],[1,6],
                            [2,5],[2,6],
                            [7,3],[7,4],
                            [8,3],[8,4],
                            [9,3],[9,4],
                            [3,0],[3,1],[3,2],
                            [4,0],[4,1],[4,2],
                            [5,7],[5,8],[5,9],
                            [6,7],[6,8],[6,9]]
    self._cars = dict()
    
    #occupy tree positions
    for t in self._tree_indexes:
      self._env[t[0],t[1]] = 0

  def position_car(self, c):
    self._env[c._start_point[0], c._start_point[1]] = c._id
    self._cars[c._id] = c
  
  def initialize_car(self):
    id = random.randint(2, 255)
    while id in self._cars.keys():
      id = random.randint(2, 255)

    self._cars[id] = None #occupy id
    
    start_point = self._available_start[random.randint(0, len(self._available_start)-1)]
    while self._env[start_point[0], start_point[1]] != 1:
      start_point = self._available_start[random.randint(0, len(self._available_start)-1)]
    
    return id, start_point
  
  def add_car(self, car):
    self._cars[car._id] = car
    self._queue.put((car))
    self._env[car._start_point[0], car._start_point[1]] = car._id
    self._queue.put((car._current_position[0], car._current_position[1], car._id))

  def isfree(self, traj):
    for cell in traj:
      if self._env[cell[0], cell[1]] != 1:
          return False
    return True
  
  def reserve_traj(self, id, traj):
    for cell in traj:
      self._env[cell[0], cell[1]] = id + 255
      self._queue.put((cell[0], cell[1], id+255))

  def free_pos(self, car):
    self._env[car._prec_position[0], car._prec_position[1]] = 1
    self._env[car._current_position[0], car._current_position[1]] = car._id

    self._queue.put((car._prec_position[0], car._prec_position[1], 1))
    self._queue.put((car._current_position[0], car._current_position[1], car._id))

  def free_car(self, car):
    self._env[car._current_position[0], car._current_position[1]] = 1
    self._queue.put((car._current_position[0], car._current_position[1], 1))
  
  def add_queue(self, queue):
    self._queue = queue