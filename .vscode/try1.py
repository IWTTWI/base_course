import matplotlib.pyplot as plt
import numpy as np
def crystal_lat_of_steel():
    # fig = plt.figure(figuresize=(10, 8))
    # mvp = fig.add_subplot(111, projection='3d')
    iron_ang = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [1, 1, 0], [0, 0, 1], [1, 0, 1], [0, 1, 1], [1, 1, 1]])
    iron_center = np.array([[0.5, 0.5, 0.5]])
    carbon_atom = np.array([[0.5, 0, 1]])
    fig = plt.figure()
    ax = fig.add_subplot(projection='3d') # or fig.add_subplot(111, projection='3d')

    # Plot the points
    ax.scatter(iron_ang[:,0], iron_ang[:,1], iron_ang[:,2], marker='o')
    
    # plt.scatter(iron_ang[:,0], iron_ang[:,1])
    # mvp.scatter(iron_center[:,0], iron_center[:,1], iron_center[:,2], l=800, c='silver')
    # mvp.scatter(carbon_atom[:,0], carbon_atom[:,1], carbon_atom[:,2], l=200, c='black',  label='Атом Углерода (C)')
    # edges = [[0, 1], [1, 3], [3, 2], [2, 0],[4, 5], [5, 7], [7, 6], [6, 4], [0, 4], [1, 5], [2, 6], [3, 7]]
    # for edge in edges:
    #     mvp.plot(iron_ang[edge, 0], iron_ang[edge, 1], iron_ang[edge, 2], 
    #             color='gray', linestyle='--', alpha=0.6)
    # mvp.set_title('Кристаллическая решетка стали (ОЦК железо + углерод)', fontsize=15),mvp.set_xlabel('x'),mvp.set_ylabel('y'),mvp.set_zlabel('Z'),mvp.legend(),mvp.set_axis_off()
    plt.savefig('Try1.png')

crystal_lat_of_steel()