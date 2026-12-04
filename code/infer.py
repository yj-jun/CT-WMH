"""Run an independently supplied compatible model without embedding cohort settings."""
import argparse,subprocess
from importlib.metadata import version

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input',required=True);p.add_argument('--output',required=True)
    p.add_argument('--model',required=True,help='Model directory supplied by the user.')
    p.add_argument('--model-fold',required=True,help='Checkpoint subdirectory index, or all. Not a subject allocation list.')
    p.add_argument('--device',choices=['cuda','cpu','mps'],default='cuda')
    a=p.parse_args()
    if version('nnunetv2')!='2.5.1':raise RuntimeError('Install nnunetv2==2.5.1.')
    subprocess.run(['nnUNetv2_predict_from_modelfolder','-i',a.input,'-o',a.output,
                    '-m',a.model,'-f',a.model_fold,'-chk','checkpoint_final.pth',
                    '-step_size','0.5','--save_probabilities','-device',a.device],check=True)
if __name__=='__main__':main()
