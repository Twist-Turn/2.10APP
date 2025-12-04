
import numpy as np, pandas as pd
from sklearn.ensemble import RandomForestRegressor
class MultimodalAggregator:
    def __init__(self):
        self.model = RandomForestRegressor(n_estimators=10, random_state=0)
        self._trained = False
    def aggregate_batch(self, records):
        if isinstance(records, list):
            df = pd.DataFrame(records)
        else:
            df = records
        num = df.select_dtypes(include='number').fillna(0)
        if num.shape[0]==0:
            num = pd.DataFrame([{'f'+str(i):0 for i in range(10)}])
        X = num.values
        if not self._trained:
            y = (X.sum(axis=1)*0.1) + (np.random.randn(X.shape[0])*0.01)
            if X.shape[0] < 5:
                X = np.vstack([X,X,X,X,X])
                y = np.hstack([y,y,y,y,y])
            self.model.fit(X,y)
            self._trained = True
        preds = self.model.predict(X)
        df_out = pd.DataFrame(num).copy()
        df_out['agg_score'] = preds
        return df_out
