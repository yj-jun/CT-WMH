"""Prepare a CT NIfTI for inference. Does not perform individual MR registration."""
import argparse
import numpy as np
import nibabel as nib
from nibabel.freesurfer.mghformat import MGHHeader
from scipy.ndimage import affine_transform

def prepare(source, destination):
    img=nib.load(source)
    data=np.asarray(img.dataobj,dtype=np.float32)
    if data.ndim!=3:raise ValueError('A 3D CT volume is required.')
    data=np.clip(data+100.,0.,400.)
    header=MGHHeader.from_header(nib.Nifti1Image(data,img.affine).header)
    header.set_data_shape((256,256,256,1));header.set_zooms((1.,1.,1.))
    header['Mdc']=[[-1,0,0],[0,0,-1],[0,1,0]]
    header['fov']=256
    header['Pxyz_c']=(img.affine @ np.r_[np.array(img.shape)/2.,1.])[:3]
    affine=header.get_affine()
    transform=np.linalg.inv(img.affine) @ affine
    out=affine_transform(data,transform,output_shape=(256,256,256),order=1,mode='constant',cval=0.)
    out=np.clip(out,0.,400.).astype(np.float32)
    nib.save(nib.Nifti1Image(out,affine),destination)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input',required=True);p.add_argument('--output',required=True)
    a=p.parse_args();prepare(a.input,a.output)
