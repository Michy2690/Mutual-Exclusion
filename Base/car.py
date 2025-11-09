import numpy as np
from matplotlib import image
import random
import copy

available_finish = [[0,5],[0,6],
                    [1,5],[1,6],
                    [2,5],[2,6],
                    [7,3],[7,4],
                    [8,3],[8,4],
                    [9,3],[9,4],
                    [3,0],[3,1],[3,2],
                    [4,0],[4,1],[4,2],
                    [5,7],[5,8],[5,9],
                    [6,7],[6,8],[6,9]]

cross_indexes = [[3,3],[3,4],[3,5],[3,6],
                  [4,3],[4,4],[4,5],[4,6],
                  [5,3],[5,4],[5,5],[5,6],
                  [6,3],[6,4],[6,5],[6,6]]

class Car():
  def __init__(self, id, start_point):
    self._id = id
    self._start_point = start_point
    self._objective = available_finish[random.randint(0, len(available_finish)-1)]
    self._current_position = self._start_point
    self._prec_position = self._current_position
    self._image = image.imread('../Immagini/car.jpg')
    self._ismoving = False
    self.apply_color()
    self.calculate_trajectory()

  def apply_color(self):
    im = np.array(self._image)
    im[:, :, 0] = random.randint(40, 255) #R
    im[:, :, 1] = random.randint(40, 255) #G
    im[:, :, 2] = random.randint(40, 255) #B
    self._image = im
    self._shadow = copy.deepcopy(im)
    self._shadow[:, :, 0] -= 40
    self._shadow[:, :, 1] -= 40
    self._shadow[:, :, 2] -= 40
  
  def move_ahead(self):
    self._ismoving = True
    self._prec_position = copy.deepcopy(self._current_position)
    self._current_position = copy.deepcopy(self._trajectory[0])
    self._trajectory.pop(0)

  def calculate_trajectory(self):
    """
    STEP 1: adjust the lane
    STEP 2: reach the intersection
    STEP 3: reach the destination
    """
    self._trajectory = []
    cur_pos = copy.deepcopy(self._current_position)
    #print(cur_pos, self._objective)
    if cur_pos[0] <= 2 and cur_pos[1] <= 4: #TOP
      #ADJUST COLUMN
      if cur_pos[1] < self._objective[1]:
        #MOVE TO THE LEFT SIDE
        while cur_pos[1] != 4:
          cur_pos[1] += 1
          self._trajectory.append(copy.deepcopy(cur_pos))
      elif cur_pos[1] > self._objective[1]:
          #MOVE TO THE RIGHT SIDE
          while cur_pos[1] != 3:
            cur_pos[1] -= 1
            self._trajectory.append(copy.deepcopy(cur_pos))

      #REACH THE INTERSECTION
      while cur_pos not in cross_indexes:
        cur_pos[0] += 1
        self._trajectory.append(copy.deepcopy(cur_pos))

      #GO TO THE DESTINATION
      if cur_pos[1] == self._objective[1]: #Destination straight
        #GO STRAIGHT TO THE DESTINATION
        while cur_pos != self._objective:
          cur_pos[0] += 1
          self._trajectory.append(copy.deepcopy(cur_pos))
        return self._trajectory

      if cur_pos[0] > self._objective[0]: #Destination on the opposite way
          #REACH THE CENTER
          while cur_pos != [5,4]:
            cur_pos[0] += 1
            self._trajectory.append(copy.deepcopy(cur_pos))
          #TURN LEFT
          while cur_pos[1] != self._objective[1]:
            cur_pos[1] += 1
            self._trajectory.append(copy.deepcopy(cur_pos))
          #REACH THE DESTINATION
          while cur_pos[0] != self._objective[0]:
            cur_pos[0] -= 1
            self._trajectory.append(copy.deepcopy(cur_pos))
          return self._trajectory

      #Destination left or right
      #REACH THE SAME ROW
      while cur_pos[0] != self._objective[0]:
        cur_pos[0] += 1
        self._trajectory.append(copy.deepcopy(cur_pos))
      #REACH THE DESTINATION
      while cur_pos[1] != self._objective[1]:
        if cur_pos[1] > self._objective[1]:
          cur_pos[1] -= 1
        else:
          cur_pos[1] += 1
        self._trajectory.append(copy.deepcopy(cur_pos))
      return self._trajectory

    if cur_pos[0] <= 6 and cur_pos[1] <= 2: #LEFT
      #ADJUST ROW
      if cur_pos[0] < self._objective[0]:
        #MOVE TO THE RIGHT SIDE
        while cur_pos[0] != 6:
          cur_pos[0] += 1
          self._trajectory.append(copy.deepcopy(cur_pos))
      elif cur_pos[0] > self._objective[0]:
          #MOVE TO THE LEFT SIDE
          while cur_pos[0] != 5:
            cur_pos[0] -= 1
            self._trajectory.append(copy.deepcopy(cur_pos))

      #REACH THE INTERSECTION
      while cur_pos not in cross_indexes:
        cur_pos[1] += 1
        self._trajectory.append(copy.deepcopy(cur_pos))

      #GO TO THE DESTINATION
      if cur_pos[0] == self._objective[0]: #Destination straight
        #GO STRAIGHT TO THE DESTINATION
        while cur_pos != self._objective:
          cur_pos[1] += 1
          self._trajectory.append(copy.deepcopy(cur_pos))
        return self._trajectory

      if cur_pos[1] > self._objective[1]: #Destination on the opposite way
          #REACH THE CENTER
          while cur_pos != [5,5]:
            cur_pos[1] += 1
            self._trajectory.append(copy.deepcopy(cur_pos))
          #TURN LEFT
          while cur_pos[0] != self._objective[0]:
            cur_pos[0] -= 1
            self._trajectory.append(copy.deepcopy(cur_pos))
          #REACH THE DESTINATION
          while cur_pos[1] != self._objective[1]:
            cur_pos[1] -= 1
            self._trajectory.append(copy.deepcopy(cur_pos))
          return self._trajectory

      #Destination top or bottom
      #REACH THE SAME COLUMN
      while cur_pos[1] != self._objective[1]:
        cur_pos[1] += 1
        self._trajectory.append(copy.deepcopy(cur_pos))
      #REACH THE DESTINATION
      while cur_pos[0] != self._objective[0]:
        if cur_pos[0] > self._objective[0]:
          cur_pos[0] -= 1
        else:
          cur_pos[0] += 1
        self._trajectory.append(copy.deepcopy(cur_pos))
      return self._trajectory

    if cur_pos[0] >= 7 and cur_pos[1] <= 6: #BOTTOM
      #ADJUST COLUMN
      if cur_pos[1] > self._objective[1]:
        #MOVE TO THE LEFT SIDE
        while cur_pos[1] != 5:
          cur_pos[1] -= 1
          self._trajectory.append(copy.deepcopy(cur_pos))
      elif cur_pos[1] < self._objective[1]:
          #MOVE TO THE RIGHT SIDE
          while cur_pos[1] != 6:
            cur_pos[1] += 1
            self._trajectory.append(copy.deepcopy(cur_pos))

      #REACH THE INTERSECTION
      while cur_pos not in cross_indexes:
        cur_pos[0] -= 1
        self._trajectory.append(copy.deepcopy(cur_pos))

      #GO TO THE DESTINATION
      if cur_pos[1] == self._objective[1]: #Destination straight
        #GO STRAIGHT TO THE DESTINATION
        while cur_pos != self._objective:
          cur_pos[0] -= 1
          self._trajectory.append(copy.deepcopy(cur_pos))
        return self._trajectory

      if cur_pos[0] < self._objective[0]: #Destination on the opposite way
          #REACH THE CENTER
          while cur_pos != [4,5]:
            cur_pos[0] -= 1
            self._trajectory.append(copy.deepcopy(cur_pos))
          #TURN LEFT
          while cur_pos[1] != self._objective[1]:
            cur_pos[1] -= 1
            self._trajectory.append(copy.deepcopy(cur_pos))
          #REACH THE DESTINATION
          while cur_pos[0] != self._objective[0]:
            cur_pos[0] += 1
            self._trajectory.append(copy.deepcopy(cur_pos))
          return self._trajectory

      #Destination left or right
      #REACH THE SAME ROW
      while cur_pos[0] != self._objective[0]:
        cur_pos[0] -= 1
        self._trajectory.append(copy.deepcopy(cur_pos))
      #REACH THE DESTINATION
      while cur_pos[1] != self._objective[1]:
        if cur_pos[1] > self._objective[1]:
          cur_pos[1] -= 1
        else:
          cur_pos[1] += 1
        self._trajectory.append(copy.deepcopy(cur_pos))
      return self._trajectory

    if cur_pos[0] <= 4 and cur_pos[1] >= 7: #RIGHT
      #ADJUST ROW
      if cur_pos[0] < self._objective[0]:
        #MOVE TO THE LEFT SIDE
        while cur_pos[0] != 4:
          cur_pos[0] += 1
          self._trajectory.append(copy.deepcopy(cur_pos))
      elif cur_pos[0] > self._objective[0]:
          #MOVE TO THE RIGHT SIDE
          while cur_pos[0] != 3:
            cur_pos[0] -= 1
            self._trajectory.append(copy.deepcopy(cur_pos))

      #REACH THE INTERSECTION
      while cur_pos not in cross_indexes:
        cur_pos[1] -= 1
        self._trajectory.append(copy.deepcopy(cur_pos))

      #GO TO THE DESTINATION
      if cur_pos[0] == self._objective[0]: #Destination straight
        #GO STRAIGHT TO THE DESTINATION
        while cur_pos != self._objective:
          cur_pos[1] -= 1
          self._trajectory.append(copy.deepcopy(cur_pos))
        return self._trajectory

      if cur_pos[1] < self._objective[1]: #Destination on the opposite way
          #REACH THE CENTER
          while cur_pos != [4,4]:
            cur_pos[1] -= 1
            self._trajectory.append(copy.deepcopy(cur_pos))
          #TURN LEFT
          while cur_pos[0] != self._objective[0]:
            cur_pos[0] += 1
            self._trajectory.append(copy.deepcopy(cur_pos))
          #REACH THE DESTINATION
          while cur_pos[1] != self._objective[1]:
            cur_pos[1] += 1
            self._trajectory.append(copy.deepcopy(cur_pos))
          return self._trajectory

      #Destination top or bottom
      #REACH THE SAME COLUMN
      while cur_pos[1] != self._objective[1]:
        cur_pos[1] -= 1
        self._trajectory.append(copy.deepcopy(cur_pos))
      #REACH THE DESTINATION
      while cur_pos[0] != self._objective[0]:
        if cur_pos[0] > self._objective[0]:
          cur_pos[0] -= 1
        else:
          cur_pos[0] += 1
        self._trajectory.append(copy.deepcopy(cur_pos))
      return self._trajectory

  def __repr__(self):
    return "Car_id : {}\nStart_point : {}\nObjective: {}\nCurrent_position: {}\nTrajectory: {}".format(self._id, self._start_point, self._objective, self._current_position, self._trajectory)
