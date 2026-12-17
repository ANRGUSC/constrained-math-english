import RosettaMath.Research
namespace RosettaMath.Research

/-- A proposed tree is trusted only after checking the spelling and scope. -/
def readExact (_s : String) (p : Phrase) (_ok : p.ok = true)
    (_spelling : render p = _s) (typed : (meaning p).isSome) : Prop :=
  (meaning p).get typed

theorem receipt (s : String) (p : Phrase) (ok : p.ok = true)
    (spelling : render p = s) (typed : (meaning p).isSome) :
    Exact s (readExact s p ok spelling typed) :=
  ⟨p, (clean_iff p).mp ok, spelling, (Option.some_get typed).symm⟩

end RosettaMath.Research
