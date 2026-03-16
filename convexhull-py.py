#!/usr/bin/env python3
"""Convex hull — Graham scan and Jarvis march."""
import argparse,json,math
def cross(O,A,B): return (A[0]-O[0])*(B[1]-O[1])-(A[1]-O[1])*(B[0]-O[0])
def graham(points):
    points=sorted(set(map(tuple,points))); n=len(points)
    if n<=1: return points
    lower=[]
    for p in points:
        while len(lower)>=2 and cross(lower[-2],lower[-1],p)<=0: lower.pop()
        lower.append(p)
    upper=[]
    for p in reversed(points):
        while len(upper)>=2 and cross(upper[-2],upper[-1],p)<=0: upper.pop()
        upper.append(p)
    return lower[:-1]+upper[:-1]
def main():
    p=argparse.ArgumentParser(); p.add_argument("file"); p.add_argument("--json",action="store_true",dest="js")
    a=p.parse_args(); points=json.load(open(a.file))
    hull=graham(points)
    if a.js: print(json.dumps(hull))
    else:
        for pt in hull: print(f"({pt[0]}, {pt[1]})")
        print(f"Hull size: {len(hull)} points")
if __name__=="__main__": main()
