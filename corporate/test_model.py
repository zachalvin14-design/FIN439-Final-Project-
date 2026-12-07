"""AI-authored regression tests; NOT the student's locked prediction."""
import copy,json,unittest
from pathlib import Path
from . import deere_project as m

class ModelTests(unittest.TestCase):
    def setUp(self):
        self.c=json.loads((Path(__file__).parent/'inputs.json').read_text())
    def test_all_cases_and_horizon(self):
        m.validate_inputs(self.c)
        for case in self.c['scenarios']:
            rows=m.forecast(self.c,case);m.validate(self.c,rows)
            self.assertEqual(len(rows),6)
            self.assertGreater(m.valuation(self.c,rows,case)['discount_times'][-1],5)
    def test_credit_losses_flow_to_earnings_and_cash(self):
        b=m.forecast(self.c);x=copy.deepcopy(self.c);x['loan_loss_rate']+=.002
        r=m.forecast(x);m.validate(x,r)
        for old,new in zip(b,r):
            self.assertLess(new['parent_net_income'],old['parent_net_income'])
            self.assertLess(new['cash'],old['cash'])
            self.assertLess(new['equity'],old['equity'])
        self.assertLess(m.valuation(x,r)['per_share'],m.valuation(self.c,b)['per_share'])
    def test_claim_bridge(self):
        b=m.valuation(self.c,m.forecast(self.c));x=copy.deepcopy(self.c);x['additional_claims']=100
        v=m.valuation(x,m.forecast(x));self.assertAlmostEqual(b['equity']-v['equity'],100)
    def test_wacc_growth_grid_direction(self):
        rows=m.forecast(self.c)
        for g in [.02,.025,.03]:
            vals=[m.valuation(self.c,rows,rate=w,g=g)['per_share'] for w in [.08,.088875,.10]]
            self.assertTrue(vals[0]>vals[1]>vals[2])
        for w in [.08,.088875,.10]:
            vals=[m.valuation(self.c,rows,rate=w,g=g)['per_share'] for g in [.02,.025,.03]]
            self.assertTrue(vals[0]<vals[1]<vals[2])
    def test_invalid_inputs_fail(self):
        for field,value in [('shares',0),('loan_loss_rate',-.01),('equipment_payables_operating_share',1.5)]:
            x=copy.deepcopy(self.c);x[field]=value
            with self.assertRaises(ValueError):m.validate_inputs(x)
        x=copy.deepcopy(self.c);x['capex_rate'].pop()
        with self.assertRaises(ValueError):m.validate_inputs(x)
    def test_cash_corruption_and_terminal_boundary(self):
        r=m.forecast(self.c);r[-1]['cash']+=100
        with self.assertRaises(ValueError):m.validate(self.c,r)
        with self.assertRaises(ValueError):m.dcf([10],[1],.025,.025)
    def test_repeatability_and_reverse_price(self):
        self.assertEqual(m.forecast(self.c),m.forecast(self.c))
        r=m.reverse_dcf(self.c);self.assertEqual(r['status'],'Solved')
        self.assertAlmostEqual(r['implied_value'],self.c['market_price'],places=6)

if __name__=='__main__':unittest.main(verbosity=2)
