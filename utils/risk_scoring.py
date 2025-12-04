
import time, numpy as np
def compute_risk_scores(aggregated_df, rl_agent=None):
    try:
        df = aggregated_df.copy()
        cols = df.select_dtypes(include='number').columns.tolist() if hasattr(df,'select_dtypes') else []
        if not cols:
            return {'timestamps':[], 'scores':{}}
        ts = [int(time.time()) - i*3 for i in range(df.shape[0])][::-1]
        # build simple category arrays if present else zeros
        pest = df.get('pest_index', df.get('f0',0)).fillna(0).tolist() if 'pest_index' in df.columns else [0]*df.shape[0]
        disease = df.get('disease_index', pest).fillna(0).tolist() if 'disease_index' in df.columns else pest
        water = df.get('water_stress', pest).fillna(0).tolist() if 'water_stress' in df.columns else pest
        market = df.get('market_volatility', pest).fillna(0).tolist() if 'market_volatility' in df.columns else pest
        climate = df.get('climate_anomaly', pest).fillna(0).tolist() if 'climate_anomaly' in df.columns else pest
        return {'timestamps': ts, 'scores': {'pest':pest, 'disease':disease, 'water':water, 'market':market, 'climate':climate}}
    except Exception:
        return {'timestamps':[], 'scores':{}}
