#!/usr/bin/env python3
"""Normalize newly generated SVG paths/labels for Atlas; run after batch generators.

Requires draft/requirements.txt. Converts curved/relative path artwork to sampled
absolute polylines, preserves visible title rows, removes text baked into geometry,
and ensures accessible motion and readable labels.
"""
from __future__ import annotations
import math
from pathlib import Path
from xml.etree import ElementTree as ET
from svgpathtools import parse_path

ROOT=Path(__file__).resolve().parents[3]
ART=ROOT/'domains/002-electronique/holograms'
ET.register_namespace('', 'http://www.w3.org/2000/svg')
NS='{http://www.w3.org/2000/svg}'
KEEP_TEXT_Y={'43','72','260','266'}

def main():
 for lo,hi in ((41,50),(51,60),(61,70),(71,80),(81,90),(91,100)):
  for n in range(lo,hi+1):
   matches=list(ART.glob(f'elec-{n:03d}-*.svg'))
   if not matches:continue
   path=matches[0]
   tree=ET.parse(path);root=tree.getroot()
   parents={child:parent for parent in root.iter() for child in parent}
   for el in list(root.iter()):
    tag=el.tag.split('}')[-1]
    if tag=='text' and el.get('y') not in KEEP_TEXT_Y:
     parents[el].remove(el);continue
    if tag!='path':continue
    segments=parse_path(el.attrib.pop('d',''));groups=[];points=[];last=None
    for segment in segments:
     if last is None or abs(complex(segment.start)-complex(last))>1e-6:
      if points:groups.append(points)
      points=[segment.start]
     steps=max(1,min(16,int(abs(segment.length(error=1e-3)/4)+1)))
     points.extend(segment.point(i/steps) for i in range(1,steps+1));last=segment.end
    if points:groups.append(points)
    parent=parents[el];index=list(parent).index(el);attrs=dict(el.attrib);attrs.setdefault('fill','none');parent.remove(el)
    for offset,group in enumerate(groups):
     poly=ET.Element(NS+'polyline',dict(attrs))
     poly.set('points',' '.join(f'{point.real:.2f},{point.imag:.2f}' for point in group))
     parent.insert(index+offset,poly);parents[poly]=parent
   if not any('atlas-motion' in el.get('class','').split() for el in root.iter()):
    choices=[el for el in root.iter(NS+'polyline') if el.get('stroke') not in (None,'none')]
    if choices:
     flow=choices[len(choices)//2];flow.set('class','atlas-motion');flow.set('stroke-dasharray',flow.get('stroke-dasharray','6 5'))
   for el in root.iter(NS+'text'):
    if el.get('font-family')=='Arial,Helvetica,sans-serif':el.set('font-family','Arial, Helvetica, sans-serif')
    if el.get('y') in {'72','260','266'}:el.set('font-size','16')
   tree.write(path,encoding='unicode',xml_declaration=True)
 print('Normalized SVG paths and visible labels for ELEC-041–100')
if __name__=='__main__':main()
