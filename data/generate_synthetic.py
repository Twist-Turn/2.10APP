
import time, random, math
import pandas as pd, numpy as np
from pathlib import Path

class SyntheticDataGenerator:
    def __init__(self, seed=0, n_locations=8):
        random.seed(seed)
        np.random.seed(seed)
        self.t0 = int(time.time())
        self.locations = self._make_locations(n_locations)
        self.history = []  # list of snapshots over time
        self._populate_history(200)

    def _make_locations(self, n):
        locs = []
        # bounding box Bangladesh ~ lat 20.7-26.6 lon 88.0-92.7
        for i in range(n):
            lat = 20.7 + random.random()*(26.6-20.7)
            lon = 88.0 + random.random()*(92.7-88.0)
            locs.append({'id': i, 'name': f'Field {i+1}', 'lat': lat, 'lon': lon})
        return locs

    def _populate_history(self, steps=200):
        t = self.t0 - steps*3
        for i in range(steps):
            snapshot = self._make_snapshot(t + i*3)
            self.history.append(snapshot)

    def _make_snapshot(self, t):
        # compute averages across locations and per-region small matrix
        pest_vals = []; disease_vals = []; water_vals = []; market_vals = []; climate_vals = []
        region_vals = []
        for loc in self.locations:
            pest = max(0, min(100, 40 + random.gauss(0,12) + math.sin(time.time()/1000)*5))
            disease = max(0, min(100, 30 + random.gauss(0,10)))
            water = max(0, min(100, 50 + random.gauss(0,20)))
            market = max(0, min(100, 20 + random.gauss(0,15)))
            climate = max(0, min(100, 10 + random.gauss(0,8)))
            pest_vals.append(pest); disease_vals.append(disease); water_vals.append(water)
            market_vals.append(market); climate_vals.append(climate)
        # small regional matrix for heatmap: 5 regions
        for r in range(5):
            region_vals.append(max(0, min(100, 30 + random.gauss(0,25))))
        snapshot = {
            't': int(t),
            'pest_avg': sum(pest_vals)/len(pest_vals),
            'disease_avg': sum(disease_vals)/len(disease_vals),
            'water_avg': sum(water_vals)/len(water_vals),
            'market_avg': sum(market_vals)/len(market_vals),
            'climate_avg': sum(climate_vals)/len(climate_vals),
            'region_vals': region_vals
        }
        return snapshot

    def get_locations(self):
        # attach a simple current risk metric
        for i,loc in enumerate(self.locations):
            loc['risk'] = int(30 + random.random()*50)
        return self.locations

    def get_history(self, n=120):
        # return last n snapshots, ensure timestamps are realistic (seconds)
        return self.history[-n:]

    def get_latest(self, n=100):
        # return per-location latest numeric records
        recs = []
        for loc in self.locations:
            recs.append({
                't': int(time.time()),
                'lat': loc['lat'],
                'lon': loc['lon'],
                'pest_index': random.random()*100,
                'disease_index': random.random()*100,
                'water_stress': random.random()*100,
                'market_volatility': random.random()*100,
                'climate_anomaly': random.random()*100,
                'notes': random.choice(['leaf spots','pest swarm','dry soil','irrigation issue'])
            })
        return recs

    def step(self):
        # advance history by one snapshot
        self.history.append(self._make_snapshot(int(time.time())))
        if len(self.history)>500: self.history = self.history[-500:]
