# -*- coding: utf-8 -*-
"""
Created on Tue Apr 15 11:22:53 2025

@author: Administor
"""

import os
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit






def mkdirectory(path):     
    if not os.path.exists(path):
        os.makedirs(path, exist_ok=True)
        
text_l=['a','b']



fig, axes = plt.subplots(1, 2, figsize=(13, 5.5)) 



for i0 in range(2):  #
   
    ax = axes[i0]
    if i0 == 0:   
        n_l = [100,200,300,400,500,600,700,800,900,1000]
        L = []  # x：L
        pc_std = []  # y：σ(p_c)
        
        for i_ in n_l:
            f=open('deal_result/pc_std.txt','r',encoding='utf-8-sig')
            for line in f:
                line=line.strip().split(',')
                if int(line[0][1:]) == i_:
                       pc_std.append(float(line[1]))
                       f.close()
                       break

        L0 = np.array(n_l)
        P_STD = np.array(pc_std)
        
       
        def power_func(L, A, alpha):
            return A * L ** alpha

        p_log = np.polyfit(np.log(L0), np.log(P_STD), deg=1)
        alpha_guess, A_guess = p_log[0], np.exp(p_log[1])
        
        # curve_fit
        popt, pcov = curve_fit(power_func, L0, P_STD, p0=[A_guess, alpha_guess])
        A_fit, alpha_fit = popt
        d_A, d_alpha = np.sqrt(np.diag(pcov))
        
        L_fit = np.logspace(np.log10(L0.min()), np.log10(L0.max()), 100)
        P_STD_fit = power_func(L_fit, A_fit, alpha_fit)
        
  
        ax.scatter(L0, P_STD, facecolors='none',edgecolors='#D7592C',s=220)
        ax.plot(L_fit, P_STD_fit, ls='-', lw=2, color='#D7592C', alpha = 1,
                label=rf'slope = {alpha_fit:.3f} $\pm$ {d_alpha:.3f}')
        
        ax.set_xlabel(r' $L$', fontsize=30)
        ax.set_ylabel(r'$\sigma(p_c)$', fontsize=30)
        ax.legend(frameon=False,fontsize=13.6)
        
       
    
    if i0 == 1:   
  
        def power_func(L, A, alpha):
            return A * L ** alpha
        
        n_l =[100,200,300,400,500,600,700,800,900,1000]
        
        L = []  
        pc_ave = []  # y：pc(L) - pc(∞)
      
        
        
        L0 = np.array(n_l)
        for i_ in n_l:
            f=open('deal_result/pc_ave.txt','r',encoding='utf-8-sig')
            for line in f:
                line=line.strip().split(',')
                if int(line[0][1:]) == i_:
                       pc_ave.append(float(line[1]))
                       f.close()
                       break
    
        P_AVE = np.array(pc_ave)
        
        
        p_log = np.polyfit(np.log(L0), np.log(P_AVE), deg=1)
        alpha_guess, A_guess = p_log[0], np.exp(p_log[1])
        
        popt, pcov = curve_fit(power_func, L0, P_AVE, p0=[A_guess, alpha_guess])
        A_fit, alpha_fit = popt
        d_A, d_alpha = np.sqrt(np.diag(pcov))
        L_fit = np.logspace(np.log10(L0.min()), np.log10(L0.max()), 100)
        P_fit = power_func(L_fit, A_fit, alpha_fit)
        ax.scatter(L0, P_AVE, facecolors='none',edgecolors='#D7592C',s=220)    
        ax.plot(L_fit, P_fit, ls='-', lw=2, color='#D7592C', alpha = 1,
                label=rf'slope = {alpha_fit:.3f} $\pm$ {d_alpha:.3f}')
        
        ax.set_xlabel(r' $L$', fontsize=30)
        ax.set_ylabel(r'$\Delta p_c(L)$', fontsize=30)
        ax.legend(frameon=False,fontsize=13.6)
        

    ax.set_xscale('log')
    ax.set_yscale('log')
    
    
    ax.tick_params(axis='x', labelsize=28)
    ax.tick_params(axis='y', labelsize=28)
    ax.text(-0.01, 1.15, text_l[i0], 
          transform=ax.transAxes,  
          fontsize=60,   
          fontfamily='SimHei',    
          ha='left', va='top')           
    
    
    ax.legend(frameon=False,fontsize=18)
   
    ax.set_title('ζ=L', fontsize=25)
    

path_line = 'SIFIG4/' 
mkdirectory(path_line)
plt.savefig(path_line + 'SI_fig4b.pdf')
plt.tight_layout()
plt.show()






   



   
