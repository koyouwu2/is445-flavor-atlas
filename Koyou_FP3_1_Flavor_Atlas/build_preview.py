# AI-assisted reproducible browser preview, generated from the same dataset.
from flavor_atlas import *
import base64

def build_preview():
    df,raw,notes=load_data(); families,detail=atlas_data(df,notes)
    payload={'familySpec':family_spec(families),'families':records(families),'detail':records(detail),'detailSpecs':{f:detail_spec(detail,f) for f in families.family},'teaNotes':records(notes[['id','family','note']]),'teas':records(df[['id','name_en','category','body','caffeine_level']]),'total':len(df),'recordings':json.loads((ROOT/'spoken_bubbles'/'recording_manifest.json').read_text(encoding='utf-8'))}
    data=json.dumps(payload,ensure_ascii=False).replace('<','\\u003c')
    ambient=base64.b64encode((ROOT/'tea_room.wav').read_bytes()).decode()
    template=(ROOT/'preview_template.html').read_text(encoding='utf-8')
    (ROOT/'flavor_atlas_preview.html').write_text(template.replace('__DATA__',data).replace('__AMBIENT__',ambient),encoding='utf-8')
    (ROOT/'flavor_atlas.vl.json').write_text(json.dumps(family_spec(families),indent=2),encoding='utf-8')
if __name__=='__main__': build_preview()
