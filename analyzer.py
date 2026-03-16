class ISOAnalyzer:
    def __init__(self):
        self.yellow_limit = 2.3
        self.orange_limit = 4.5
        self.red_limit = 7.1

    def classify_status(self, rms_value):
        if rms_value <= self.yellow_limit:
            return "[NORMAL] Zone A - Healthy"
        elif rms_value <= self.orange_limit:
            return "[WARNING] Zone B - Acceptable"
        elif rms_value <= self.red_limit:
            return "[ALERT] Zone C - Unsatisfactory"
        else:
            return "[CRITICAL] Zone D - Damage Likely"