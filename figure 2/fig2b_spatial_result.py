# -*- coding: utf-8 -*-
"""
Created on Tue Apr 15 11:22:53 2025

@author: Administor
"""

import os
import numpy as np
import pickle as pk 
import matplotlib.pyplot as plt
import copy
import ast
import networkx as nx



def mkdirectory(path):     
    if not os.path.exists(path):
        os.makedirs(path, exist_ok=True)
        

   
    
  

def deal_t_active(source_p,i,avg_k,zetas,T_active):
    f_w2 = open(f'deal_result/3、12、1000_cascade_dynamic/T={T_active}_avgk={avg_k}_t_S(gc)_nodes_zeta{zetas[0]}_{source_p}.txt','a+', encoding='utf-8-sig')
    f_w2.write('p'+ str(source_p)+'\t')
    dic_t_active = {}
    f_time_active = open('deal_result/NetID'+str(i)+'_avgk'+str(avg_k)+'_zeta'+str(zetas[0])+'/source'+str(source_p)+'_T'+str(T_active)+'/time_result/active_result.txt','r',encoding='utf-8-sig')
    for line in f_time_active:
        line = line.strip().split('\t')
        for step_active in line[2:]:
            s_active = step_active.strip().split(';')
            dic_t_active[int(s_active[0])] = []
            for j in s_active[1:]:
                dic_t_active[int(s_active[0])].append(j)
                
    f_time_active.close()
    for key in dic_t_active:
        dic_t_active[key] = [eval(item) for item in dic_t_active[key]]
        
    t_max = max(dic_t_active.keys())
        
    for t in range(1, t_max+1):
        dic_t_active[t].extend(dic_t_active[t-1])
            
    with open(networkpath + f'NetID{i}_avgk{avg_k}_zeta{zetas[0]}_spatialNet.pkl', 'rb') as f:
        G_initial = pk.load(f)  
    
    dic_t_pfinal = {}
    for n in range(0,t_max+1):
        dic_t_pfinal[n] = 0
    for n in dic_t_active:
        print('source_p:'+str(source_p)+'_step'+str(n))
        G = copy.deepcopy(G_initial)  
        
        G1 = nx.subgraph(G, dic_t_active[n])
        components = list(nx.connected_components(G1))  
        if len(components) == 0 :
            dic_t_pfinal[n]=0
            f_w2.write('null'+'\t')
        else:
            largest_component = max(components, key=len) 
            dic_t_pfinal[n] = int(len(largest_component))/(L_side**2)
            for lcc_nodes in largest_component:
                f_w2.write(str(lcc_nodes)+';')
            f_w2.write('\t')
    f_w2.write('\n')
    f_w2.close()
    dic_t_active_num ={}
    for t in dic_t_active:
        dic_t_active_num[t]=len(dic_t_active[t])/(L_side**2)
    return dic_t_pfinal,dic_t_active_num

    
       
if __name__ == "__main__":
    # 网络涉及到的参数 
    networkpath = 'network/'   # 网络文件夹 
    L_side = 1000   # Lattice length
    zetas = [12]
    avg_k = 10   # 平均度
    i = 0
    source_pro = [0.229]  # 初始激活节点的比例:[0.01, 0.02, 0.03, 0.04,... 0.98,0.99,1.0]

    T_active = 6  # 邻居中有>=2个处于active时,inactive → active
    
    sim_time = 1
    
    f_w = open(f'deal_result/T={T_active}_avgk={avg_k}_t_S(gc)_zeta{zetas[0]}.txt','a+', encoding='utf-8-sig')
    f_w0 = open(f'deal_result/T={T_active}_avgk={avg_k}_t_active_zeta{zetas[0]}.txt','a+', encoding='utf-8-sig')
    
    
    for source_p in source_pro:
        f_w.write('p'+ str(source_p)+'\t')
        f_w0.write('p'+ str(source_p)+'\t')
        
        d_t_pfinal,Dic_t_active_num = deal_t_active(source_p,i,avg_k,zetas,T_active)
        for m in d_t_pfinal: 
            f_w.write('t'+ str(m)+','+str(d_t_pfinal[m])+'\t')
            
        f_w.write('\n')
        for m in Dic_t_active_num: 
            f_w0.write('t'+ str(m)+','+str(Dic_t_active_num[m])+'\t')
            
        f_w0.write('\n')
    f_w.close()
    f_w0.close()
    
    
    
    
    

 
    
    
            
        
                
            
            
    
    
    
    
    