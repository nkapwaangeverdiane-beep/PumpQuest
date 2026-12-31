from app.base import charger_score, est_debloque, sauve_score


def test_sauvegarde_et_deblocage(tmp_path):
  fichier= tmp_path / "progression.json"
  assert not est_debloque("shelby", 2, fichier)
  
  score= charger_score("shelby", 1, fichier) 
  score.soumettre("ab")
  score.soumettre(None)
  sauve_score("shelby", 1, score, fichier)
  
  relu= charger_score("shelby", 1, fichier)
  assert relu.points == 85
  assert relu.tentatives == 2
  assert est_debloque("shelby", 2, fichier)