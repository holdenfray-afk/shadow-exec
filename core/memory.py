import json, os
from datetime import datetime


class ShadowMemory:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        os.makedirs(data_dir, exist_ok=True)
        self.missions = self._load("missions.json", [])
        self.learnings = self._load("learnings.json", [])
        self.notes = self._load("target_notes.json", {})
        self.dna_profiles = self._load("dna_profiles.json", {})

    def _path(self, name):
        return os.path.join(self.data_dir, name)

    def _load(self, name, default):
        p = self._path(name)
        if os.path.exists(p):
            try:
                with open(p) as f:
                    return json.load(f)
            except:
                pass
        return default

    def _save(self, name, data):
        with open(self._path(name), "w") as f:
            json.dump(data, f, indent=2)

    # ── MISSIONS ──
    def log_mission(self, victim, playbook):
        m = {
            "id": f"M{len(self.missions)+1:03d}",
            "date": datetime.now().isoformat(),
            "victim": victim,
            "playbook": playbook[:800],
            "outcome": "",
            "yield": 0,
            "status": "planned"
        }
        self.missions.append(m)
        self._save("missions.json", self.missions)
        return m["id"]

    def update_outcome(self, mission_id, outcome, yield_amount=0):
        for m in self.missions:
            if m["id"] == mission_id:
                m["outcome"] = outcome
                m["yield"] = yield_amount
                m["status"] = "done"
        self._save("missions.json", self.missions)

    # ── LEARNINGS ──
    def add_learning(self, category, text):
        self.learnings.append({
            "date": datetime.now().isoformat(),
            "category": category,
            "learning": text
        })
        self._save("learnings.json", self.learnings)

    # ── TARGET NOTES ──
    def add_note(self, target_id, note):
        self.notes.setdefault(target_id, []).append({
            "date": datetime.now().isoformat(),
            "note": note
        })
        self._save("target_notes.json", self.notes)

    def get_notes(self, target_id):
        return self.notes.get(target_id, [])

    # ── DNA PROFILES ──
    def save_dna(self, target_id, dna_data):
        self.dna_profiles[target_id] = {
            "date": datetime.now().isoformat(),
            **dna_data
        }
        self._save("dna_profiles.json", self.dna_profiles)

    def get_dna(self, target_id):
        return self.dna_profiles.get(target_id, {})

    # ── ANALYTICS ──
    def get_analytics(self):
        done = [m for m in self.missions if m["status"] == "done"]
        if not done:
            return {"total": 0, "message": "No completed missions yet."}

        total_yield = sum(m.get("yield", 0) for m in done)
        avg_yield = total_yield / len(done) if done else 0

        return {
            "total_missions": len(self.missions),
            "completed": len(done),
            "total_yield": total_yield,
            "avg_yield": round(avg_yield, 2),
            "success_rate": round(len(done) / max(len(self.missions), 1) * 100, 1),
            "learnings_count": len(self.learnings),
            "targets_tracked": len(self.notes)
        }

    # ── CONTEXT BUILDER ──
    def context(self):
        c = "\n=== MEMORY ===\n"
        for m in self.missions[-5:]:
            c += f"{m['id']}: {str(m['victim'])[:80]} -> {str(m['outcome'])[:80]}\n"
        for l in self.learnings[-10:]:
            c += f"[{l['category']}] {l['learning'][:120]}\n"
        for tid, dna in list(self.dna_profiles.items())[-3:]:
            scores = dna.get("scores", {})
            c += f"DNA[{tid}]: {scores}\n"
        return c
