# -*- coding: utf-8 -*-
"""
Created on Sat Oct 25 21:15:13 2025

@author: Administor
"""

# -*- coding: utf-8 -*-
"""
Created on Tue Apr 15 11:22:53 2025

@author: Administor
"""
import os
import random
import pickle as pk 
import copy 
import time
import networkx as nx
import numpy as np
import math



z = 10
T = 6

def Q_T(u):
    # Q_T(u) = 1 - sum_{k=0}^{T-1} e^{-u} u^k / k!
    s = 0.0
    for k in range(0, T):
        s += math.exp(-u) * (u**k) / math.factorial(k)
    return 1.0 - s

# Given S, compute p from derivative condition:
# (1-p) * z * e^{-u} u^{T-1} / (T-1)! = 1  => p = 1 - 1/denom
def p_from_S_by_derivative(S):
    u = z * S
    denom = z * math.exp(-u) * (u**(T-1)) / math.factorial(T-1)
    if denom <= 0:
        return None
    return 1.0 - 1.0 / denom

# Residual of self-consistency S = p + (1-p) Q_T(zS)
def residual(S):
    p = p_from_S_by_derivative(S)
    if p is None or not (0.0 < p < 1.0):
        return None
    u = z * S
    Q = Q_T(u)
    return S - (p + (1-p) * Q)


# refine first interval with bisection
def refine(a,b,eps=1e-8):
    fa = residual(a); fb = residual(b)
    if fa is None or fb is None:
        return None
    for _ in range(60):
        m = 0.5*(a+b)
        fm = residual(m)
        if fm is None:
            a = m; continue
        if abs(fm) < eps:
            return m
        if fa*fm <= 0:
            b = m; fb = fm
        else:
            a = m; fa = fm
    return 0.5*(a+b)


def mkdirectory(path):     
    if not os.path.exists(path):
        os.makedirs(path, exist_ok=True)
        

def save(ResultPath, results):  
   pk.dump(results, open(ResultPath, "wb"))
   
   
def percolation_course(g,list_active,dic_status,t_active,max_steps,l_nodes):
    for i_t in range(1,max_steps):  
        add_active = []   
        inactive_nodes = list(set(l_nodes)-set(list_active)) 
        for inactive_n in inactive_nodes:  
            t_calculate = 0  
            for m in g.neighbors(inactive_n):  
                if dic_status[m][0] == 'active':  
                    t_calculate += 1
            if t_calculate >= t_active:  
                add_active.append(inactive_n)
        for a in add_active:
            dic_status[a] = ['active',i_t]
            list_active.append(a)
        if len(add_active) == 0:  
            break
    
    return dic_status

        
def Get_P_infinite(dic_status_cal):
    list_active_cal =[]   
    dic_1 = {}   
    for i_cal in dic_status_cal:
        if dic_status_cal[i_cal][0] == 'active':
            list_active_cal.append(i_cal)
            if int(dic_status_cal[i_cal][1]) not in dic_1:   
                dic_1[int(dic_status_cal[i_cal][1])] = []    
            dic_1[int(dic_status_cal[i_cal][1])].append(dic_status_cal[i_cal][0])   
    
    G1 = nx.subgraph(G, list_active_cal)  
    connected_components = sorted(nx.connected_components(G1), key=len, reverse=True)  
    if len(connected_components) == 0 :
        p_inf = 0
    else:
        largest_component = connected_components[0]  
        p_inf = int(len(largest_component))/(L**2)
  
    sorted_dic = dict(sorted(dic_1.items()))  
    if len(sorted_dic) != 0:
    
        max_step = max(sorted_dic.keys()) 
    else:
        max_step = 0           
    return p_inf,max_step
    

def find_pc(zeta,L_nodes_random,avg_k,T_active,G,i,sim_t,L_nodes,L,mid):
    print('Random-Percolation for zeta:%d, position:%d' % (zeta, mid))   # bootstrap  
    Dic_status_original = {}  
    for node in G.nodes():  
        Dic_status_original[node] = ['inactive',-1]
    


    Dic_status = copy.deepcopy(Dic_status_original)  
    List_source = L_nodes_random[:mid] 
    List_active = []  
    for source_positive in List_source: 
        Dic_status[source_positive] = ['active', 0] 
        List_active.append(source_positive)  
    Dic_status_random = percolation_course(G,List_active,Dic_status,T_active,max_steps,L_nodes)  
    random_p_infinite,random_p_NOI=Get_P_infinite(Dic_status_random)
    
    
    
    
       
            
    return random_p_infinite,random_p_NOI
    

def find_critical_p(zeta,L_nodes_random,avg_k,T_active,G,i,sim_t,L_nodes,L):
    n = len(L_nodes_random)
    max_possible = n // 3  
    # low=1，high=max_possible
    low = 1
    high = max_possible
    critical_k = 0  
    random_p_infinite_list = {} 
    random_p_noi = {}
    
    
    while low <= high:
        mid = (low + high) // 2  
        
       
        random_p_inf,random_p_n = find_pc(zeta,L_nodes_random,avg_k,T_active,G,i,sim_t,L_nodes,L,mid)
        source_p=mid/(L**2)
        random_p_infinite_list[source_p]=random_p_inf
        random_p_noi[source_p]=random_p_n
        
        if random_p_inf>0.9:
            
            critical_k = mid  
            high = mid - 1
        else:
            
            low = mid + 1
    return critical_k,random_p_infinite_list,random_p_noi 
    
  


    
       
if __name__ == "__main__":
    networkpath = 'network/'   
    L_list=[100,200,300,400,500,600,700,800,900,1000]
    dic_L_avepc={}
    for L in L_list:
        N = L * L 
        zeta = L
        avg_k = 10   
        i = 0  
        T_active = 6 
        sim_time = 100  
        with open(networkpath + f'NetID{i}_avgk{avg_k}_zeta{zeta}_spatialNet.pkl', 'rb') as f:
            G = pk.load(f)  #pickle.load 
        L_nodes = []    
        for node in G.nodes():  
            L_nodes.append(node)   
        
    
        max_steps = 5000000   
        
        path_write_pinf = 'deal_result/zeta='+str(zeta)+'/NetID='+str(i)+'/'
        mkdirectory(path_write_pinf) 
        pc_L =[]
        for sim_t in range(sim_time):  
            init_t = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(time.time()))
            print(sim_t, init_t)
            L_nodes_random = random.sample(L_nodes, k=len(L_nodes))  

            critical_p,random_p_infinite_l,random_p_noi_l = find_critical_p(zeta,L_nodes_random,avg_k,T_active,G,i,sim_t,L_nodes,L)
            pc_L.append(critical_p/(L**2))
        dic_L_avepc[L]=sum(pc_L)/len(pc_L)
        
        
    # scan S in (0,1) to find sign changes, then refine with bisection
    Ss = np.linspace(1e-4, 0.9999, 20000)
    vals = []
    for s in Ss:
        r = residual(s)
        vals.append(r if r is not None else np.nan)

    # find intervals where sign changes
    intervals = []
    for i in range(len(Ss)-1):
        a, b = Ss[i], Ss[i+1]
        ra, rb = vals[i], vals[i+1]
        if np.isnan(ra) or np.isnan(rb):
            continue
        if ra == 0.0:
            intervals.append((a,a))
        elif ra * rb < 0:
            intervals.append((a,b))
    if intervals:
        a,b = intervals[0]
        S_c = refine(a,b)
        pc_infty = p_from_S_by_derivative(S_c)
        
    else:
        print("No root interval found; try different scan resolution.")
    f=open('deal_result/pc_ave.txt','a+',encoding='utf-8-sig')
    for L in L_list:  # L
        pc_a = abs(dic_L_avepc[L]-pc_infty)
        f.write('L'+str(L)+','+str(pc_a)+'\n')
    f.close()
        
        
            
        
    
    
    


   
   
    
   
        
    
        
        
        
    
    
    
    
    
    
    

    
    
    
    