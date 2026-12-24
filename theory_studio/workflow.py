"""Deterministic evidence gate for independent short-video agent reviews.

This does not invoke AI models or publish videos. Reviews are recorded by
independent agents; the gate checks completeness, thresholds and artifact identity.
"""
from __future__ import annotations
import hashlib
import math
import re
from pathlib import Path

HASH = re.compile(r"^[0-9a-f]{64}$")
COMMIT = re.compile(r"^[0-9a-f]{40}$")
PLATFORMS = {"youtube_shorts", "facebook_reels"}
TARGETS = {"preview": (540, 960, 15), "final": (1080, 1920, 30)}

def sha256_file(path: Path) -> str:
    digest=hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):
            digest.update(chunk)
    return digest.hexdigest()

def _number(x):
    return isinstance(x,(int,float)) and not isinstance(x,bool) and math.isfinite(x)

def _str(x):
    return isinstance(x,str) and bool(x.strip())

def _matching(evidence,commit,digest):
    return evidence.get("source_commit")==commit and evidence.get("video_sha256")==digest

def _review_issues(review,role,minimum,maximum,commit,digest):
    reasons=[]
    if not isinstance(review,dict):
        return [f"{role} review is missing"]
    if review.get("reviewer_role")!=role: reasons.append(f"{role} role mismatch")
    if review.get("decision")!="pass": reasons.append(f"{role} did not pass")
    if not _matching(review,commit,digest): reasons.append(f"{role} review references the wrong revision or render")
    score=review.get("score")
    if not _number(score) or not minimum<=score<=maximum:
        reasons.append(f"{role} score must be {minimum}–{maximum}")
    if type(review.get("critical_findings")) is not int or review.get("critical_findings")!=0:
        reasons.append(f"{role} has unresolved or unspecified critical findings")
    if review.get("actual_video_reviewed") is not True:
        reasons.append(f"{role} has not independently reviewed the actual video")
    if not _str(review.get("report")):
        reasons.append(f"{role} review report is missing")
    return reasons

def stage_issues(manifest,stage):
    """Return blocking findings for a preview or final delivery stage."""
    if stage not in TARGETS: raise ValueError("stage must be preview or final")
    entry=manifest.get(stage)
    if not isinstance(entry,dict): return [f"{stage} render evidence is missing"]
    commit=manifest.get("source_commit")
    digest=entry.get("video_sha256")
    reasons=[]
    if not isinstance(commit,str) or not COMMIT.fullmatch(commit):
        reasons.append("a full source Git commit SHA is required")
    if not isinstance(digest,str) or not HASH.fullmatch(digest):
        reasons.append(f"{stage} requires actual video SHA-256")
    if not _str(entry.get("artifact")): reasons.append(f"{stage} artifact is missing")
    technical=entry.get("technical")
    if not isinstance(technical,dict):
        reasons.append(f"{stage} technical report is missing")
    else:
        if not _matching(technical,commit,digest):
            reasons.append(f"{stage} technical report references wrong revision or render")
        if technical.get("decision")!="pass" or technical.get("decoded_ok") is not True:
            reasons.append(f"{stage} must decode successfully and pass technical QA")
        expected_w,expected_h,expected_fps=TARGETS[stage]
        if (technical.get("width"),technical.get("height"))!=(expected_w,expected_h):
            reasons.append(f"{stage} resolution must be {expected_w}x{expected_h}")
        fps=technical.get("fps")
        if not _number(fps) or abs(fps-expected_fps)>0.05:
            reasons.append(f"{stage} must be {expected_fps} fps")
        duration=technical.get("duration_seconds")
        if not _number(duration) or not 20<=duration<=60:
            reasons.append(f"{stage} duration must be 20–60 seconds")
        if not _str(technical.get("report")):
            reasons.append(f"{stage} technical report location is missing")
    science=entry.get("science_review")
    cinema=entry.get("cinematic_review")
    reasons+=_review_issues(science,"science_examiner",27,30,commit,digest)
    reasons+=_review_issues(cinema,"cinematic_director",63,70,commit,digest)
    if isinstance(science,dict) and isinstance(cinema,dict):
        a,b=science.get("score"),cinema.get("score")
        if _number(a) and _number(b) and a+b<90:
            reasons.append("combined review score must be at least 90/100")
        if science.get("reviewer_id")==cinema.get("reviewer_id"):
            reasons.append("science and cinematic reviews must have distinct reviewer IDs")
        for review in (science,cinema):
            if not _str(review.get("reviewer_id")):
                reasons.append("reviewer identity is required")
            elif review.get("reviewer_id")==manifest.get("production_agent_id"):
                reasons.append("production agent cannot approve its own video")
    return reasons

def evaluate(manifest):
    """Derive a stage from evidence. No editable status can bypass a gate."""
    base=[]
    if manifest.get("schema_version")!=1: base.append("schema_version must be 1")
    for key in ("project_id","topic","scene_id","production_agent_id"):
        if not _str(manifest.get(key)): base.append(f"{key} is required")
    platforms=manifest.get("platforms")
    if not isinstance(platforms,list) or not platforms or any(not isinstance(p,str) or p not in PLATFORMS for p in platforms):
        base.append("valid target platform(s) are required")
    if base: return {"status":"invalid_manifest","blocking":base}
    preview=stage_issues(manifest,"preview")
    if preview: return {"status":"draft_or_preview_revision","blocking":preview}
    final=stage_issues(manifest,"final")
    if final: return {"status":"preview_approved_final_pending","blocking":final}
    final_entry=manifest["final"]
    owner=manifest.get("owner_approval")
    if not (isinstance(owner,dict) and owner.get("decision")=="approve"
            and owner.get("role")=="project_owner"
            and owner.get("video_sha256")==final_entry["video_sha256"]
            and owner.get("source_commit")==manifest["source_commit"]
            and _str(owner.get("evidence"))):
        return {"status":"ready_for_owner_review","blocking":["record explicit owner approval for this exact final video before publishing"]}
    return {"status":"owner_approved","blocking":[]}

def check_artifact(manifest,stage,path):
    """Compare the actual local MP4 bytes with the evidence manifest."""
    entry=manifest.get(stage)
    return isinstance(entry,dict) and entry.get("video_sha256")==sha256_file(Path(path))
