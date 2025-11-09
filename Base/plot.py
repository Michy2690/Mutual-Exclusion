import numpy as np
import matplotlib.pyplot as plt
from matplotlib import image
from matplotlib.animation import FuncAnimation

class PlotProcess():

  def __init__(self):
    self._rows = 10
    self._cols = 10
    self._env = np.ones((self._rows, self._cols), dtype=np.int64)
    self._tree = image.imread('../Immagini/tree.jpg')
    self._tree_indexes = [[0,0],[0,1],[0,2],[0,7],[0,8],[0,9],
                          [1,0],[1,1],[1,2],[1,7],[1,8],[1,9],
                          [2,0],[2,1],[2,2],[2,7],[2,8],[2,9],
                          [7,0],[7,1],[7,2],[7,7],[7,8],[7,9],
                          [8,0],[8,1],[8,2],[8,7],[8,8],[8,9],
                          [9,0],[9,1],[9,2],[9,7],[9,8],[9,9]]
    self._cross = image.imread('../Immagini/street.jpg')
    self._cross_indexes = [[3,3],[3,4],[3,5],[3,6],
                           [4,3],[4,4],[4,5],[4,6],
                           [5,3],[5,4],[5,5],[5,6],
                           [6,3],[6,4],[6,5],[6,6]]
    self._leftside_topdown = image.imread('../Immagini/street_top_left.jpg')
    self._leftside_td_indexes = [[0,3],[0,5],
                                 [1,3],[1,5],
                                 [2,3],[2,5],
                                 [7,3],[7,5],
                                 [8,3],[8,5],
                                 [9,3],[9,5]]
    self._rightside_topdown = image.imread('../Immagini/street_top_right.jpg')
    self._rightside_td_indexes = [[0,4],[0,6],
                                  [1,4],[1,6],
                                  [2,4],[2,6],
                                  [7,4],[7,6],
                                  [8,4],[8,6],
                                  [9,4],[9,6]]
    self._leftside_rightleft = image.imread('../Immagini/street_right_left.jpg')
    self._leftside_rl_indexes = [[4,0],[6,0],
                                  [4,1],[6,1],
                                  [4,2],[6,2],
                                  [4,7],[6,7],
                                  [4,8],[6,8],
                                  [4,9],[6,9]]
    self._rightside_rightleft = image.imread('../Immagini/street_right_right.jpg')
    self._rightside_rl_indexes = [[3,0],[5,0],
                                 [3,1],[5,1],
                                 [3,2],[5,2],
                                 [3,7],[5,7],
                                 [3,8],[5,8],
                                 [3,9],[5,9]]
    
    self._cars = dict()
    #occupy tree positions
    for t in self._tree_indexes:
      self._env[t[0],t[1]] = 0
    
  def initialize_plot(self, queue):
    self._queue = queue
    self._ims = []
    self._fig, self._axs = plt.subplots(self._rows, self._cols)
    self._fig.suptitle("Mutual Exclusive Cross")
    ims = []
    for i in range(self._rows):
        row = []
        for j in range(self._cols):
            im = self._axs[i, j].imshow(self._cross)
            row.append(im)
        ims.append(row)
    self._ims = ims

    self.start_animation()
    plt.show()

  def show(self, frame):
    #update the environment reading from the queue (from the main process)
    while not self._queue.empty():
        message = self._queue.get()
        print(message)
        if type(message) is tuple:
          i, j, value = message
          self._env[i, j] = value
        else:
          car = message
          self._cars[car._id] = car
          print(self._cars)
        

    ims_ret = []
    for i in range(self._rows):
      for j in range(self._cols):
        self._axs[i, j].set_axis_off()
        
        if self._env[i, j] > 1:
          id = self._env[i, j] - 255

          if id <= 0: #car
            car = self._cars[self._env[i, j]]

            self._ims[i][j].set_array(car._image)
          else: #position reserved to a car
            car = self._cars[id]

            self._ims[i][j].set_array(car._shadow)
          ims_ret.append(self._ims[i][j])
          continue
        if [i, j] in self._tree_indexes:
          self._ims[i][j].set_array(self._tree)
          ims_ret.append(self._ims[i][j])
          continue
        if [i, j] in self._cross_indexes:
          self._ims[i][j].set_array(self._cross)
          ims_ret.append(self._ims[i][j])
          continue
        if [i, j] in self._leftside_td_indexes:
          self._ims[i][j].set_array(self._leftside_topdown)
          ims_ret.append(self._ims[i][j])
          continue
        if [i, j] in self._rightside_td_indexes:
          self._ims[i][j].set_array(self._rightside_topdown)
          ims_ret.append(self._ims[i][j])
          continue
        if [i, j] in self._leftside_rl_indexes:
          self._ims[i][j].set_array(self._leftside_rightleft)
          ims_ret.append(self._ims[i][j])
          continue
        if [i, j] in self._rightside_rl_indexes:
          self._ims[i][j].set_array(self._rightside_rightleft)
          ims_ret.append(self._ims[i][j])
          continue
    
    plt.draw()
    return ims_ret
  
  def start_animation(self):
    self._ani = FuncAnimation(self._fig, self.show, blit=True, interval=1000)