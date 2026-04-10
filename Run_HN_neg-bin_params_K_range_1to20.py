# -*- coding: utf-8 -*-
"""
Created on Fri Apr 10 18:02:41 2026

@author: jefis
"""

from HeirNets import HeirarchicalNets
import numpy as np
from matplotlib import pyplot as plt
import networkx as nx
from datetime import datetime
import powerlaw


for rs in range(20):
    print("This is the r value: ", rs+1)
    #For saving, first the date, then a "unique" identifier (just the numbers related to the time)
    Now = datetime.now()
    Date = Now.strftime("%m-%d-%Y")
    Identifier = Now.strftime("%H%M%S")
    
    #Load the code for generating networks
    HN = HeirarchicalNets()
    
    #Setting up all of the quantities for saving
    SaveDict = {}
    
    #Set the total number of nodes
    n = 10000
    SaveDict['n'] = n
    HN.set_n(n)
    
    #Set the "age range" to connect to, should be a positive integer
    age_range = rs+1
    SaveDict['age_range'] = age_range
    HN.set_r(age_range)
    
    #Set the probability of connecting to nodes within the age range
    age_range_prob = 0.5
    SaveDict['age_range_probability'] = age_range_prob
    HN.set_p(age_range_prob)
    
    
    #If Negative Binomial distribution uncomment the below 4 lines
    DistributionType = "NegativeBinomial"
    dist_params = [0.1,0.005]
    HN.set_cond_type(DistributionType)
    HN.set_cond_params(dist_params)
    
    #Adding more to dictionary which will be saved
    SaveDict['distribution'] = DistributionType
    SaveDict['dist_params'] = dist_params 
    
    #Set up for running over a number of graphs
    NumTrials = 100
    SaveDict['NumTrials'] = NumTrials
    DegreeDists = np.zeros((n,NumTrials))
    Assortativitys = np.zeros(NumTrials)
    Clusterings = np.zeros(NumTrials)
    TestLogNormal = np.zeros(NumTrials)
    LogNormal_p = np.zeros(NumTrials)
    PowerLaw_alpha = np.zeros(NumTrials)
    for i in range(NumTrials):
        print("This is the graph number I am working on : ", i+1)
        print()
        print("I have started making the graph...")
        print()
        #A = HN.HeirNet()
        G = HN.HeirNet()
        print("I am done making the graph! Now on to calculations")
        print()
        #Assuming this is an undirected graph, otherwise need to change line below 
        #G = nx.Graph(A)
        
        #If you want a directed graph uncomment below and comment out above line
        #G = nx.DiGraph(A)
        
        
        #Now to compute the degree of all nodes
        S = np.array(G.degree())
        S = S[:,1]
        #S = np.sum(A,1)
        DegreeDists[:,i] = S
        
        print("I am now working on the degree assortativity...")
        print()
        deg_assort = nx.degree_assortativity_coefficient(G)
        Assortativitys[i] = deg_assort
        print("This is the degree assortativity: ", deg_assort)
        print()
    
        
        print("I am now working on the clustering coefficient...")
        print()
        clustering = nx.average_clustering(G)
        Clusterings[i] = clustering
        print("This is the average clustering: ", clustering)
        print()
        results = powerlaw.Fit(S,discrete=True)
        PowerLaw_alpha[i] = results.power_law.alpha
        print(results.power_law.alpha)
        print()
        R, p = results.distribution_compare('power_law', 'lognormal')
        print("powerlaw R: ", str(R))
        print()
        print("powerlaw p: ", str(p))
        TestLogNormal[i] = R
        LogNormal_p[i] = p
    
    
    print()
    print()
    print("Mean Assortativity: ",np.mean(Assortativitys))
    print("st. dev. Assortativity: ", np.std(Assortativitys))
    print("Mean Clustering Coeff: ",np.mean(Clusterings))
    print("st. dev. Cluster: ", np.std(Clusterings))
    SaveDict['degrees'] = DegreeDists
    SaveDict['degree_assortativitys'] = Assortativitys
    SaveDict['clustering_coefficients'] = Clusterings
    SaveDict['power_law_alpha'] = PowerLaw_alpha
    SaveDict['log_normal_r'] = TestLogNormal
    SaveDict['log_normal_p'] = LogNormal_p
    
    np.savez("New_Heirarchical_Nets_Distribution_"+"r_"+str(age_range) +"_"+DistributionType+"_" +"_NumNodes_" +str(n)+"_"+Date+"_Identifier_"+Identifier+".npz",SaveDict)