import numpy as np
def moment_distribution_method(num_spans, loads, spans):
    #'''perform moment distribution method for a beam with multiple spans 
    # parameters : num_spans(int): Number of spans in the beam 
    # loads (list): List of applied loads on the spans .
    # spans (list): List of Lengths of the spans 
    # Returns dict : Dictionary with moments at each joint'''
    #initialise the parameters
    
    E = 1.0 # modulus of elasticity 
    I = 1.0 # moment of inertia
    
    #stiffness matrix and moment matrix(for unknown moments at internal joints)
    #setup matrices for distribution
    num_joints = num_spans + 1
    stiffness_matrix = np.zeros((num_joints, num_joints))
    moment_matrix = np.zeros((num_joints, 1))

    #fill stiffness matrix based on beam properties
    for i in range(num_spans):
        length = spans[i]
        stiffness = 12 * E * I/ length ** 3
        #add stiffness contributions for each joint
        stiffness_matrix[i, i] += stiffness
        stiffness_matrix[i, i + 1] -= stiffness
        stiffness_matrix[i + 1 ,i] -= stiffness
        stiffness_matrix[i + 1, i + 1] += stiffness

        #apply loads as fixed end moments 
        load = loads[i]
        fixed_end_moment = load * length**2 / 12 #fixed end moment for udl 
        moment_matrix[i] += fixed_end_moment
        moment_matrix[i + 1] -= fixed_end_moment
        #apply boundary conditions (moment at fixed supports is zero)
        #set moments at first and last joint to Zero
        stiffness_matrix[0, :] = 0   #first support is fixed moment is zero
        stiffness_matrix[-1, :] = 0   #last support is fixed moment is zero
        stiffness_matrix[0,0] = 1
        stiffness_matrix[-1,-1] = 1
        moment_matrix[0] = 0
        moment_matrix[-1] = 0
        #solve for moments 
        try:
            moments = np.linalg.solve(stiffness_matrix,moment_matrix)
        except np.linalg.LinAlgError as e:
            print('Error: {e}')
            return None
        
        # output results
        results = {}
        for i in range(num_joints):
            results[f'joint {i + 1}'] = moments[i][0]
        return results

# example 
num_spans = 3
loads = [10,20,15] # applied loads kn 
spans = [5, 6, 4] # lenghts of spans m
moments = moment_distribution_method(num_spans, loads, spans)
if moments:
    print('Moments at each joint:')
    for joint, moment in moments.items():
        print(f'{joint}: {moment:.2f} KNm')