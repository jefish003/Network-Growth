# -*- coding: utf-8 -*-
"""
Created on Mon Nov 22 16:04:10 2021

@author: fishja
"""

import numpy as np
from scipy.special import factorial
import networkx as nx
import itertools

"""HeirarchicalNets is a class which contains functions for creating heirarchical
networks"""

class HeirarchicalNets:
    
    def __init__(self):
        #Initial parameters
        
        #Initial range of "similarly aged nodes"
        self.r = 10
        #Initial number of nodes
        self.n = 10000
        #Initial probability of attaching to similarly aged nodes
        self.p = 0.5
        #Initial node "conductance" distribution
        self.cond_type = "Poisson"
        #Conductance distribution parameters
        self.cond_params = [5]
        #Determine whether or not network should be guaranteed to be connected
        self.connected = True
        
    def set_r(self,r):
        #r should be an integer value in [0,n]
        self.r = r
    
    def set_n(self,n):
        #n should be an integer value in [3,00)
        self.n = n
    
    def set_p(self,p):
        #p should be a probability in [0,1]
        self.p = p
    
    def set_cond_type(self,Type):
        #The conductance distribution type, currently can only be
        #set to either Poisson or NegativeBinomial
        self.cond_type = Type
        
    def set_connected(self,TF):
        #This quantity should be Boolean
        self.connected = TF
    
    def set_cond_params(self,params):
        #The conductance distribution parameters, should be a list or other
        #iterable
        self.cond_params = params
    
    def calc_z(self,lam,nu,Tol=1e-16):
       Iter = 0
       j = 0
       Z = 0
       q = 100
       while q>Tol:
           q = (lam**j)/(factorial(j)**nu)
           Z = Z+q
           j = j+1
   
       return Z
    
    def cmp_pdf(self,k,lam,nu,Tol=1e-16):
        Z = self.calc_z(lam,nu,Tol)
        P = (lam**k)/(Z*factorial(k)**nu)
        return P
    
    def cmp_cdf(self,k,lam,nu,Tol=1e-16):
        #print(k)
        try:
            Pr = np.zeros(k.shape)
        except:
            k = np.array([k])
            #print("second spot: ",k)
            Pr = np.zeros(k.shape)
        #print("third spot: ",k)
        for i in range(len(k)):
            ks = np.arange(k[i]+1)
            P = self.cmp_pdf(ks,lam,nu,Tol)
            Pr[i] = np.sum(P)
        
        return Pr
            
    
    def cmp_sample(self,lam,nu,n,Tol=1e-16):
        Sample = np.zeros(n)
        for i in range(n):
            P = -1
            R = np.random.rand()
            k = -1
            while R>P:
                k = k+1
                P = self.cmp_cdf(k,lam,nu,Tol)
            
            Sample[i] = k
        return Sample
        
    def n_choose_k(self,Iterable,k=2):
        L = list(itertools.combinations(Iterable,k))
        return L
    
    def HeirNet(self):
        if self.n <2:
            raise ValueError("Too few nodes")
        
        if self.r < 0:
            raise ValueError("r cannot be smaller than 0")
        
        if self.r>self.n:
            print("Warning setting r = n")
            self.r = self.n
        
        if self.p<0 or self.p>1:
            raise ValueError("p must be between 0 and 1")
        
        if self.cond_type != "Poisson" and self.cond_type != "NegativeBinomial" and self.cond_type!="ConwayMaxwellPoisson":
            raise ValueError("Currently only 'Poisson' and 'NegativeBinomial' are allowed for cond_type")
        
        if not isinstance(self.connected,bool):
            raise ValueError("connected parameter must be a bool")
        
        G = nx.Graph()
        #A = np.zeros((self.n,self.n))
        #A[0,1] = 1
        #A[1,0] = 1
        G.add_edge(0,1)
        
        for i in range(2,self.n):
            
            if self.cond_type == "Poisson": 
                NumConnect = np.random.poisson(self.cond_params[0])
            
            if self.cond_type == "NegativeBinomial":
                NumConnect = np.random.negative_binomial(self.cond_params[0],self.cond_params[1])
            
            if self.cond_type == "ConwayMaxwellPoisson":
                NumConnect = self.cmp_sample(self.cond_params[0],self.cond_params[1],1)
                NumConnect = int(NumConnect[0])
            
            if self.connected:
                NumConnect = 1+NumConnect#np.max([1,NumConnect])
            
            if NumConnect >= i:
                if self.r >=i:
                    List = self.n_choose_k(np.arange(i+1))
                    #print(i,List)
                    G.add_edges_from(List)
                    #A[i,0:i] = 1
                    #A[0:i,i] = 1
                else:
                    List = self.n_choose_k(np.arange(i-self.r,i+1))
                    G.add_edges_from(List)
            else:
                if i> self.r:
                    Wh = np.where(np.random.rand(NumConnect)>1-self.p)
                    Wh = Wh[0]
                    LenWh = len(Wh)
                    Range = np.arange(i-self.r,i)
                    FullRange = np.arange(i)
                    Diff = np.setdiff1d(FullRange,Range)
                    np.random.shuffle(Range)
                    Edges = i*np.ones((len(Range[0:LenWh]),2))
                    Edges[:,1] = Range[0:LenWh]
                    #A[Range[0:LenWh],i] = 1
                    #A[i,Range[0:LenWh]] = 1
                    Edges = list(zip(Edges[:,0],Edges[:,1]))
                    G.add_edges_from(Edges)
                    np.random.shuffle(Diff)
                    DiffLen = NumConnect-LenWh
                    
                    if DiffLen < len(Diff):
                        Edges = i*np.ones((DiffLen,2))
                        Edges[:,1] = Diff[0:DiffLen]
                        Edges = list(zip(Edges[:,0],Edges[:,1]))
                        G.add_edges_from(Edges)
                        #A[i,Diff[0:DiffLen]] = 1
                        #A[Diff[0:DiffLen],i] = 1
                    else:
                        Edges = i*np.ones((len(Diff),2))
                        Edges[:,1] = Diff
                        Edges = list(zip(Edges[:,0],Edges[:,1]))
                        G.add_edges_from(Edges)
                        #A[i,Diff] = 1
                        #A[Diff,i] = 1
                    
                else:
                    Range = np.arange(i)
                    np.random.shuffle(Range)
                    Edges = i*np.ones((NumConnect,2))
                    Edges[:,1] = Range[0:NumConnect]
                    Edges = list(zip(Edges[:,0],Edges[:,1]))
                    G.add_edges_from(Edges)
                    #print(i,Range,NumConnect)
                    #A[Range[0:NumConnect],i] = 1
                    #A[i,Range[0:NumConnect]] = 1
        return G
                        
                    
            
            
        