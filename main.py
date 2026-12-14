import os

FORMULA = """1 BIBLE(Nara,10),verbatim: round face,brown skin,amber eyes,3 freckles L cheek,black bob+coral clip R,3.5 heads,mustard coat #E8A317,teal scarf #17877B,navy boots,brass key. Sheet:front/¾/profile,6 expr,4 poses,palette,white bg;pick hero.
2 LOCK seed4217+shot#;hero ref@.8/shot;LoRA.7/IP-Adapt.6 if any;freeze wardrobe/props,3 bg plates;match-cut end→start,6f dissolve=time jump.
3 SHOT '[BIBLE],[action/emotion],[med 35mm,push-in],[soft window L],cel 2D,clean line' NEG morph/outfit change,extra fingers,new character,text,flicker
4 SOUND 1 preset always:bright alto,150wpm,+2st;13 chars/s,.4s pauses;dialogue first,lip-sync to it,check M/B/P;amb-28dB,music-18 duck-6 under speech,SFX on action frame.
5 FINISH 720p24;approve only if clip side/hex/key match bible;temporal deflicker+denoise,interp pans24→48,upscale2x,grain3%;H.264 1080p/9:16,30fps,16Mbps,AAC320k,-14LUFS.
6 FIX drift→ref+.1/motion-.1;outfit→hex+neg;flicker→lower CFG;lips→retime audio;voice→same preset/seed,never re-clone."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
