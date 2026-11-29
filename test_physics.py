import unittest
from physics import *
class PhysicsTests(unittest.TestCase):
    def shot(self,x,y):
        d=Drop(*ORIGIN,*aim_velocity(x,y))
        for _ in range(400):
            r=d.advance(STEP)
            if r:return r
        self.fail('drop not resolved')
    def test_center(self):
        k,x,y,z=self.shot(0,BOWL_Y);self.assertEqual(k,'hit');self.assertAlmostEqual(y,BOWL_Y,places=3)
    def test_rim(self):self.assertEqual(self.shot(.53,BOWL_Y)[0],'rim')
    def test_floor(self):self.assertEqual(self.shot(1.5,BOWL_Y)[0],'floor')
    def test_accounting(self):
        s=Score(4)
        for kind in ('hit','rim','floor','hit'):self.assertTrue(s.emit());s.impact(kind)
        self.assertFalse(s.emit());self.assertTrue(s.complete);self.assertEqual(s.accuracy,50)
    def test_pending(self):
        s=Score(1);s.emit();self.assertFalse(s.complete);s.impact('hit');self.assertTrue(s.complete)
    def test_inertia(self):
        a=smooth_aim((0,0),(1,1),STEP,.13);self.assertTrue(0<a[0]<1)
    def test_drift(self):
        a=effective_aim((0,BOWL_Y),0,STAGES[0],1)
        b=effective_aim((0,BOWL_Y),1,STAGES[0],.5)
        self.assertNotEqual(a,b)
    def test_harder_stages(self):
        self.assertLess(STAGES[0].sway,STAGES[2].sway);self.assertLess(STAGES[0].lag,STAGES[2].lag)
if __name__=='__main__':unittest.main()
