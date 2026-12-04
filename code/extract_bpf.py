"""Read the two volume measurements from a user-supplied FreeSurfer aseg.stats."""
import argparse,json

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--stats',required=True);a=p.parse_args()
    values={}
    with open(a.stats) as stream:
        for line in stream:
            if line.startswith('# Measure '):
                parts=line.split(',');values[parts[0].removeprefix('# Measure ').strip()]=float(parts[-2])
    brain=values['BrainSegNotVent'];tiv=values['EstimatedTotalIntraCranialVol']
    if tiv<=0:raise ValueError('eTIV must be positive.')
    print(json.dumps(dict(brain_volume_mm3=brain,eTIV_mm3=tiv,BPF=brain/tiv)))
if __name__=='__main__':main()
