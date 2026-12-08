import json
from pathlib import Path
import subprocess
import sys
import unittest
from challenge_cards import CARDS, experiment, render

class ChallengeTests(unittest.TestCase):
    def test_balanced_alternating_trials_for_every_size(self):
        for key in CARDS:
            for pairs in range(2,11):
                trials=experiment(key,pairs)['trials']
                self.assertEqual([t['trial'] for t in trials],list(range(1,2*pairs+1)))
                order=''.join(t['condition'] for t in trials)
                self.assertEqual(order.count('A'),pairs)
                self.assertEqual(order.count('B'),pairs)
                self.assertEqual(order[:4],'ABBA')

    def test_each_card_has_measurement_controls_and_reflection(self):
        for key in CARDS:
            result=experiment(key)
            text=render(result)
            for fragment in ['KEEP FIXED:',result['measure'],'Prediction','Observation','Next single change']:
                self.assertIn(fragment,text)

    def test_invalid_requests(self):
        for pairs in [0,1,11,True,2.5]:
            with self.assertRaises(ValueError): experiment('straight-drive',pairs)
        with self.assertRaises(ValueError): experiment('unknown')

    def test_independent_result(self):
        result=experiment('straight-drive')
        result['fixed'].clear()
        self.assertEqual(len(experiment('straight-drive')['fixed']),3)

    def test_cli(self):
        path=str(Path(__file__).with_name('challenge_cards.py'))
        result=subprocess.run([sys.executable,path,'attachment-guide','--pairs','2','--json'],capture_output=True,text=True)
        self.assertEqual(result.returncode,0)
        self.assertEqual(len(json.loads(result.stdout)['trials']),4)
        result=subprocess.run([sys.executable,path,'straight-drive','--pairs','1'],capture_output=True,text=True)
        self.assertEqual(result.returncode,2)

if __name__=='__main__': unittest.main()
