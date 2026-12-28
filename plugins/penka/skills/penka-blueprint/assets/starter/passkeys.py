"""Optional WebAuthn second factor for the localhost sample."""
import secrets,time,json,sqlite3
try:
    import webauthn as wa
    from webauthn.helpers.structs import AuthenticatorSelectionCriteria,UserVerificationRequirement,PublicKeyCredentialDescriptor
    from webauthn.helpers.exceptions import WebAuthnException
except ImportError:
    wa=None

def install(db):
    db.execute('create table if not exists passkey(uid integer primary key, credential blob unique, public blob, counter integer)')
    db.execute('create table if not exists challenges(binding blob primary key, value blob, expires integer)')

def begin(db,uid,name,binding):
    if not wa:raise ValueError()
    row=db.execute('select credential from passkey where uid=?',(uid,)).fetchone()
    challenge=secrets.token_bytes(32)
    uv=UserVerificationRequirement.REQUIRED
    if row:
        opts=wa.generate_authentication_options(rp_id='localhost',challenge=challenge,allow_credentials=[PublicKeyCredentialDescriptor(id=row[0])],user_verification=uv)
    else:
        opts=wa.generate_registration_options(rp_id='localhost',rp_name='Penka Local',user_name=name,user_id=secrets.token_bytes(32),challenge=challenge,
              authenticator_selection=AuthenticatorSelectionCriteria(user_verification=uv))
    db.execute('delete from challenges where expires<=?',(time.time(),))
    db.execute('insert or replace into challenges values(?,?,?)',(binding,challenge,int(time.time())+90))
    return dict(register=not row,options=json.loads(wa.options_to_json(opts)))

def finish(db,uid,binding,origin,credential):
    challenge=db.execute('select value from challenges where binding=? and expires>?',(binding,time.time())).fetchone()
    db.execute('delete from challenges where binding=?',(binding,))
    if not wa or not challenge or not isinstance(credential,dict):return False
    row=db.execute('select credential,public,counter from passkey where uid=?',(uid,)).fetchone()
    opts=dict(credential=credential,expected_challenge=challenge[0],expected_rp_id='localhost',expected_origin=origin,require_user_verification=True)
    try:
        if row:
            result=wa.verify_authentication_response(**opts,credential_public_key=row[1],credential_current_sign_count=row[2])
            if not secrets.compare_digest(result.credential_id,row[0]):return False
            db.execute('update passkey set counter=? where uid=?',(result.new_sign_count,uid))
        else:
            result=wa.verify_registration_response(**opts)
            db.execute('insert into passkey values(?,?,?,?)',(uid,result.credential_id,result.credential_public_key,result.sign_count))
        return True
    except (WebAuthnException,ValueError,TypeError,KeyError,sqlite3.IntegrityError):return False
