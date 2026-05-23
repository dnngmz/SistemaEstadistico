import pandas as pd
import numpy as np

def aplicar_muestreo(df, columna, tipo_muestreo, max_size=200):
    n_total = len(df)
    size = min(max_size, n_total)
    
    if tipo_muestreo == "aleatorio_simple":
        return df.sample(n=size, random_state=42)
        
    elif tipo_muestreo == "sistematico":
        step = max(1, n_total // size)
        sampled = df.iloc[::step]
        return sampled.head(size)
        
    elif tipo_muestreo == "estratificado":
        try:
            df_temp = df.copy()
            df_temp['estrato'] = pd.qcut(df_temp[columna], q=4, duplicates='drop')

            sampled = df_temp.groupby('estrato', group_keys=False).apply(lambda x: x.sample(n=int(len(x)/n_total * size), random_state=42) if len(x) > 0 else x)

            if len(sampled) < size and len(sampled) < len(df_temp):
                faltan = size - len(sampled)
                restantes = df_temp.drop(sampled.index)
                sampled = pd.concat([sampled, restantes.sample(min(faltan, len(restantes)))])
            elif len(sampled) > size:
                sampled = sampled.sample(size)
            return sampled.drop(columns=['estrato'])
        except Exception:
            return df.sample(n=size, random_state=42)
            
    elif tipo_muestreo == "conglomerados":

        num_clusters = max(2, n_total // size * 2) 
        df_temp = df.copy()
        df_temp['cluster'] = np.arange(n_total) % num_clusters
        
        clusters_elegidos = np.random.choice(df_temp['cluster'].unique(), size=num_clusters, replace=False)
        sampled = pd.DataFrame()
        
        for c in clusters_elegidos:
            chunk = df_temp[df_temp['cluster'] == c]
            sampled = pd.concat([sampled, chunk])
            if len(sampled) >= size:
                break
        
        sampled = sampled.head(size)
        return sampled.drop(columns=['cluster'])
    
    return df.sample(n=size, random_state=42)
