# -*- coding: utf-8 -*-
"""
Created on Mon Nov 22 17:57:58 2021

@author: fishja
"""



from HeirNets import HeirarchicalNets
import numpy as np
from matplotlib import pyplot as plt
import networkx as nx
from datetime import datetime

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
age_range = 2
SaveDict['age_range'] = age_range
HN.set_r(age_range)

#Set the probability of connecting to nodes within the age range
age_range_prob = 0.8
SaveDict['age_range_probability'] = age_range_prob
HN.set_p(age_range_prob)

#If doing Poisson distribution uncomment the below 4 lines and comment the other distributions
DistributionType = "Poisson"
dist_params = [2]
HN.set_cond_type(DistributionType)
HN.set_cond_params(dist_params)

#If Negative Binomial distribution uncomment the below 4 lines
# DistributionType = "NegativeBinomial"
# dist_params = [1/199,0.005]
# HN.set_cond_type(DistributionType)
# HN.set_cond_params(dist_params)

#If Conway-Maxwell-Poisson Distribution uncomment the below 4 lines
#DistributionType = "ConwayMaxwellPoisson"
#dist_params = [1.01,0.005]
#HN.set_cond_type(DistributionType)
#HN.set_cond_params(dist_params)

#Adding more to dictionary which will be saved
SaveDict['distribution'] = DistributionType
SaveDict['dist_params'] = dist_params 

#Set up for running over a number of graphs
NumTrials = 100
Diameters = np.zeros(NumTrials)
DegreeDists = np.zeros((n,NumTrials))
Assortativitys = np.zeros(NumTrials)
Clusterings = np.zeros(NumTrials)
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
    
    print("Now I am calculating the diameter, this may take some time... ")
    print()
    #Diam = nx.diameter(G)
    #Diameters[i] = Diam
    #print("This is the diameter of the graph G: ",Diam)
    print()
    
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

print()
print()
print()
print("Mean diameter: ", np.mean(Diameters))
print("st. deviation diameter: ",np.std(Diameters))
print("Mean Assortativity: ",np.mean(Assortativitys))
print("st. dev. Assortativity: ", np.std(Assortativitys))
print("Mean Clustering Coeff: ",np.mean(Clusterings))
print("st. dev. Cluster: ", np.std(Clusterings))
SaveDict['diameters'] = Diameters
SaveDict['degrees'] = DegreeDists
SaveDict['degree_assortativitys'] = Assortativitys
SaveDict['clustering_coefficients'] = Clusterings

np.savez("New_Heirarchical_Nets_Distribution_" +DistributionType+"_" +"_NumNodes_" +str(n)+Date+"_Identifier_"+Identifier+".npz",SaveDict)
 
